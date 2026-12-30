#!/bin/bash
# 每 4 秒同步一次，持续运行
while true; do
    python3 /usr/share/nginx/html/v6/sync_3d_live.py
    sleep 4
done
