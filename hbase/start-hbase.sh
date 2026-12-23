#!/bin/bash
set -e
# 1) Jalankan HBase Master+RegionServer+ZooKeeper (mode standalone, daemon di latar belakang)
/opt/hbase/bin/start-hbase.sh
# 2) Jalankan Thrift server di latar depan (menjaga kontainer tetap hidup, log -> docker logs)
HBASE_HEAPSIZE=512m exec /opt/hbase/bin/hbase thrift start -p 9090
