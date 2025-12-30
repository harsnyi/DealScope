#!/bin/bash
set -e

# Variables
POSTGRES_USER=airflow
POSTGRES_PASSWORD=MyStrongPassword123
POSTGRES_DB=airflow
MOUNT_POINT=/data/postgres

# Update system
apt-get update -y
apt-get upgrade -y

# Install dependencies
apt-get install -y \
    ca-certificates \
    curl \
    gnupg \
    lsb-release \
    apt-transport-https \
    software-properties-common

# Install Docker if not present
if ! command -v docker >/dev/null 2>&1; then
    curl -fsSL https://get.docker.com | sh
fi

systemctl enable docker
systemctl start docker

# Add ubuntu to docker group
usermod -aG docker ubuntu

DEVICE=$(lsblk -ndo NAME,SIZE,TYPE,MOUNTPOINT | awk '$3=="disk" && $4=="" {print "/dev/"$1}' | head -n1)

if [ -z "$DEVICE" ]; then
    echo "No extra EBS device found, exiting."
    exit 1
fi

if ! blkid $DEVICE >/dev/null 2>&1; then
    mkfs.ext4 $DEVICE
fi

mkdir -p $MOUNT_POINT
mount | grep -q "$MOUNT_POINT" || mount $DEVICE $MOUNT_POINT
grep -qs "$MOUNT_POINT" /etc/fstab || echo "$DEVICE $MOUNT_POINT ext4 defaults,nofail 0 2" >> /etc/fstab
chown -R ubuntu:ubuntu $MOUNT_POINT

# Pull Postgres image
docker pull postgres:13

# Remove old container if exists
docker rm -f postgres || true

# Run Postgres container
docker run -d \
    --name postgres \
    --restart unless-stopped \
    -p 5432:5432 \
    -e POSTGRES_USER=$POSTGRES_USER \
    -e POSTGRES_PASSWORD=$POSTGRES_PASSWORD \
    -e POSTGRES_DB=$POSTGRES_DB \
    -v $MOUNT_POINT:/var/lib/postgresql/data \
    postgres:13
