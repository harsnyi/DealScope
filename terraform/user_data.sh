#!/bin/bash
apt update && apt upgrade -y

apt install -y docker.io

systemctl enable docker
systemctl start docker

usermod -aG docker ubuntu

docker pull harsnyi/ds-upload-image:0.0.1
docker pull harsnyi/ds-fetch-image:0.0.1

mkdir -p /data/scraper/output
chown ubuntu:ubuntu /data/scraper/output


#TODO :START USE ANSIBLE