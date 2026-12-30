#!/usr/bin/env python3
"""
sync_3d_live.py - 从 task_dag.json 生成 live-state.json
每 4 秒运行一次，实现实时同步
"""
import json
import os
from datetime import datetime

# 获取脚本所在目录
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
TASK_DAG_PATH = os.path.join(SCRIPT_DIR, 'task_dag.json')
LIVE_STATE_PATH = os.path.join(SCRIPT_DIR, 'live-state.json')

def sync():
    # 读取 task_dag.json
    if not os.path.exists(TASK_DAG_PATH):
        print(f'Error: {TASK_DAG_PATH} not found')
        return False
    
    with open(TASK_DAG_PATH, 'r', encoding='utf-8') as f:
        task_dag = json.load(f)
    
    # 生成 live-state.json
    live_state = {
        'schema_version': task_dag.get('schema_version', 1),
        'source': 'task_dag.json',
        'updated_at': task_dag.get('updated_at', ''),
        'synced_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'sync_note': '实时联动 task_dag.json · 自动同步',
        'metrics': task_dag.get('metrics', {}),
        'running_workers': [
            pid for pid, p in task_dag.get('people', {}).items()
            if p.get('state') == 'delivering'
        ],
        'active_flows': task_dag.get('active_flows', []),
        'people': {}
    }
    
    # 转换人员数据
    for pid, person in task_dag.get('people', {}).items():
        live_state['people'][pid] = {
            'id': pid,
            'name': person.get('name', ''),
            'state': person.get('state', ''),
            'status': person.get('status', ''),
            'task': person.get('task', ''),
            'blocker': person.get('blocker', ''),
            'color': person.get('color', '#0e9bb5'),
            'activeTask': person.get('task', ''),
            'runningCount': person.get('runningCount', 0),
            'chain': person.get('chain', [])
        }
    
    # 写入 live-state.json
    with open(LIVE_STATE_PATH, 'w', encoding='utf-8') as f:
        json.dump(live_state, f, ensure_ascii=False, indent=2)
    
    # 同时更新 distillation/v6 目录（如果有）
    alt_dir = '/usr/share/nginx/html/distillation/v6'
    if os.path.exists(alt_dir):
        alt_path = os.path.join(alt_dir, 'live-state.json')
        with open(alt_path, 'w', encoding='utf-8') as f:
            json.dump(live_state, f, ensure_ascii=False, indent=2)
    
    print(f'Synced at {live_state["synced_at"]} | Running: {len(live_state["running_workers"])}')
    return True

if __name__ == '__main__':
    sync()
