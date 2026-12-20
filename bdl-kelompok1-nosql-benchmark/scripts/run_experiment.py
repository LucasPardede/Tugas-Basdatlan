#!/usr/bin/env python3
"""
Orkestrator eksperimen (jalan di HOST, hanya butuh Python 3 + Docker; tanpa pustaka tambahan).

Per pengulangan (run) skrip ini:
  1. memastikan HANYA database target yang hidup (yang lain dihentikan -> adil),
  2. (opsional) restart database agar cache dingin,
  3. mencatat spesifikasi lingkungan (sekali) -> results/raw/<db>/environment.txt,
  4. merekam docker stats (RAM/CPU) tiap ~1 detik selama benchmark,
  5. menjalankan skrip benchmark di kontainer 'bench' dan menyimpan log konsol,
  6. flush data lalu mengukur ukuran penyimpanan di disk.

Contoh:
  python scripts/run_experiment.py --db cassandra --runs 3
  python scripts/run_experiment.py --db hbase --runs 3
"""
import argparse, csv, json, platform, subprocess, sys, threading, time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CFG = {
    "cassandra": {"container": "bdl_cassandra", "script": "cassandra/benchmark_cassandra.py", "other": "hbase"},
    "hbase": {"container": "bdl_hbase", "script": "hbase/benchmark_hbase.py", "other": "cassandra"},
}


def sh(cmd, check=False):
    r = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True)
    if check and r.returncode != 0:
        sys.exit(f"[ERROR] {' '.join(cmd)}\n{r.stdout}\n{r.stderr}")
    return r


def log(msg):
    print(f"[{datetime.now():%H:%M:%S}] {msg}", flush=True)


def wait_healthy(container, timeout=900):
    t0 = time.time()
    while time.time() - t0 < timeout:
        r = sh(["docker", "inspect", "-f", "{{.State.Health.Status}}", container])
        status = r.stdout.strip()
        if status == "healthy":
            return
        log(f"menunggu {container} healthy (status: {status or 'belum ada'}) ...")
        time.sleep(10)
    sys.exit(f"{container} tidak healthy dalam {timeout} detik. Cek: docker logs {container}")


def record_environment(db, outdir, args):
    c = CFG[db]["container"]
    lines = [f"Waktu pencatatan : {datetime.now().isoformat(timespec='seconds')}",
             f"Host OS/Python   : {platform.platform()} / Python {platform.python_version()}",
             "--- docker version / compose ---",
             sh(["docker", "version", "--format", "Client {{.Client.Version}} | Server {{.Server.Version}}"]).stdout.strip(),
             sh(["docker", "compose", "version"]).stdout.strip(),
             "--- sumber daya yang terlihat oleh Docker (NCPU, MemTotal bytes) ---",
             sh(["docker", "info", "--format", "NCPU={{.NCPU}} MemTotal={{.MemTotal}} OS={{.OperatingSystem}}"]).stdout.strip(),
             "--- batas kontainer database (NanoCpus 1e9 = 1 CPU, Memory bytes) ---",
             sh(["docker", "inspect", c, "--format", "Image={{.Config.Image}} NanoCpus={{.HostConfig.NanoCpus}} Memory={{.HostConfig.Memory}}"]).stdout.strip(),
             "--- versi database ---"]
    if db == "cassandra":
        lines.append(sh(["docker", "exec", c, "nodetool", "version"]).stdout.strip())
    else:
        lines.append(sh(["docker", "exec", c, "bash", "-c", "/opt/hbase/bin/hbase version 2>&1 | head -n 3"]).stdout.strip())
    lines += ["--- env DB_* (dari .env) ---",
              sh(["docker", "inspect", c, "--format", "{{range .Config.Env}}{{println .}}{{end}}"]).stdout.strip()]
    (outdir / "environment.txt").write_text("\n".join(lines) + "\n")
    log(f"lingkungan dicatat -> {outdir / 'environment.txt'}")


class StatsSampler(threading.Thread):
    def __init__(self, container, path):
        super().__init__(daemon=True)
        self.container, self.path, self.stop_evt = container, path, threading.Event()

    def run(self):
        with open(self.path, "w", newline="") as f:
            w = csv.writer(f); w.writerow(["time", "mem_usage", "cpu_percent"])
            while not self.stop_evt.is_set():
                r = sh(["docker", "stats", "--no-stream", "--format", "{{.MemUsage}}|{{.CPUPerc}}", self.container])
                if r.returncode == 0 and "|" in r.stdout:
                    mem, cpu = r.stdout.strip().split("|")
                    w.writerow([datetime.now().isoformat(timespec="seconds"), mem, cpu]); f.flush()
                self.stop_evt.wait(0.5)


def measure_storage(db, outdir, run, compact):
    c = CFG[db]["container"]
    res = {}
    if db == "cassandra":
        sh(["docker", "exec", c, "nodetool", "flush", "bdl"])
        du = lambda: sh(["docker", "exec", c, "bash", "-c",
                         "du -sk --exclude=snapshots /var/lib/cassandra/data/bdl | cut -f1"]).stdout.strip()
        res["flushed_kb"] = int(du() or 0)
        if compact:
            sh(["docker", "exec", c, "nodetool", "compact", "bdl", "ai_corpus"])
            res["compacted_kb"] = int(du() or 0)
    else:
        shell = lambda cmd: sh(["docker", "exec", c, "bash", "-c", f"echo \"{cmd}\" | /opt/hbase/bin/hbase shell -n"])
        du = lambda: sh(["docker", "exec", c, "bash", "-c",
                         "du -sk /hbase-data/data/data/default/ai_corpus | cut -f1"]).stdout.strip()
        shell("flush 'ai_corpus'"); time.sleep(5)
        res["flushed_kb"] = int(du() or 0)
        if compact:
            shell("major_compact 'ai_corpus'"); time.sleep(60)
            res["compacted_kb"] = int(du() or 0)
    (outdir / f"storage_run{run}.json").write_text(json.dumps(res, indent=2))
    log(f"ukuran penyimpanan run{run}: {res}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", choices=list(CFG), required=True)
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--no-restart", action="store_true", help="Jangan restart DB antar-run")
    ap.add_argument("--compact", action="store_true", help="Ukur juga ukuran setelah major compaction")
    ap.add_argument("--extra", nargs=argparse.REMAINDER, default=[], help="Argumen tambahan ke skrip benchmark")
    a = ap.parse_args()
    c = CFG[a.db]
    outdir = ROOT / "results" / "raw" / a.db
    outdir.mkdir(parents=True, exist_ok=True)

    if not (ROOT / ".env").exists():
        sys.exit("File .env belum ada. Jalankan: cp .env.example .env  (lalu sesuaikan & bekukan nilainya)")

    log("membangun kontainer klien (bench) ...")
    sh(["docker", "compose", "build", "bench"], check=True)
    if not (ROOT / "dataset/data/ai_corpus_100k.csv").exists():
        log("dataset belum ada, membangkitkan ...")
        subprocess.run(["docker", "compose", "run", "--rm", "bench", "python", "dataset/generate_dataset.py"],
                       cwd=ROOT, check=True)

    log(f"menghentikan {CFG[c['other']]['container']} (hanya satu DB hidup)")
    sh(["docker", "compose", "stop", c["other"]])
    log(f"menyalakan {c['container']} ...")
    sh(["docker", "compose", "up", "-d", "--build", a.db], check=True)
    wait_healthy(c["container"])
    record_environment(a.db, outdir, a)

    for run in range(1, a.runs + 1):
        log(f"========== {a.db.upper()} RUN {run}/{a.runs} ==========")
        if run > 1 and not a.no_restart:
            sh(["docker", "compose", "restart", a.db], check=True)
            wait_healthy(c["container"])
        if a.db == "cassandra":
            sh(["docker", "exec", c["container"], "nodetool", "clearsnapshots"])
        sampler = StatsSampler(c["container"], outdir / f"run{run}_docker_stats.csv")
        sampler.start()
        t0 = time.time()
        cmd = ["docker", "compose", "run", "--rm", "bench", "python", c["script"], "--run-id", str(run)] + a.extra
        with open(outdir / f"run{run}_console.log", "w") as logf:
            p = subprocess.Popen(cmd, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            for line in p.stdout:
                sys.stdout.write(line); logf.write(line)
            p.wait()
        sampler.stop_evt.set(); sampler.join(timeout=10)
        if p.returncode != 0:
            sys.exit(f"[ERROR] benchmark run {run} gagal (kode {p.returncode}). Lihat log di atas.")
        log(f"run {run} selesai dalam {time.time() - t0:.0f} detik")
        measure_storage(a.db, outdir, run, a.compact)

    log("SELESAI. Lanjut: ulangi untuk DB satunya, lalu: docker compose run --rm bench python analysis/aggregate_results.py")


if __name__ == "__main__":
    main()
