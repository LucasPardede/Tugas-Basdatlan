# HBase standalone (1 node, filesystem lokal) + Thrift server untuk klien Python (happybase)
FROM eclipse-temurin:11-jdk-jammy
ARG HBASE_VERSION=2.5.10
RUN apt-get update && apt-get install -y --no-install-recommends curl procps ca-certificates \
    && rm -rf /var/lib/apt/lists/*
RUN curl -fsSL "https://archive.apache.org/dist/hbase/${HBASE_VERSION}/hbase-${HBASE_VERSION}-bin.tar.gz" \
      | tar -xz -C /opt && ln -s /opt/hbase-${HBASE_VERSION} /opt/hbase
ENV HBASE_HOME=/opt/hbase
ENV PATH="${PATH}:/opt/hbase/bin"
COPY hbase-site.xml /opt/hbase/conf/hbase-site.xml
COPY start-hbase.sh /start-hbase.sh
RUN chmod +x /start-hbase.sh && mkdir -p /hbase-data
EXPOSE 9090 16010
ENTRYPOINT ["/start-hbase.sh"]
