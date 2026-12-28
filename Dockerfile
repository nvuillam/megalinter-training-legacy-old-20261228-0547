# cron -f has to run as root, and a cron container has no service for a health check to query
# checkov:skip=CKV_DOCKER_3:cron -f has to run as root
# trivy:ignore:DS-0002
# trivy:ignore:DS-0026
FROM ubuntu:24.04
# Package versions are not pinned: Ubuntu removes old ones from its archive, which would break the build
# hadolint ignore=DL3008
RUN apt-get update \
    && apt-get install -y --no-install-recommends python3 cron mailutils \
    && rm -rf /var/lib/apt/lists/*
COPY . /opt/reviewer-stats
CMD ["cron", "-f"]
