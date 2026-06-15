"""配置管理模块"""

import os
import yaml
from pathlib import Path


DEFAULT_CONFIG = {
    "host": {
        "name": "家庭电脑"
    },
    "monitor": {
        "interval": 300,
        "interface": ""
    },
    "services": [
        {
            "name": "远程桌面",
            "enabled": True,
            "port": 3389,
            "protocol": "rdp",
            "url_template": "[{ipv6}]:{port}"
        }
    ],
    "notifications": {
        "email": {
            "enabled": False,
            "smtp_server": "smtp.qq.com",
            "smtp_port": 465,
            "use_ssl": True,
            "username": "",
            "password": "",
            "from_addr": "",
            "to_addrs": []
        },
        "wechat_work": {
            "enabled": False,
            "webhook_url": ""
        },
        "dingtalk": {
            "enabled": False,
            "webhook_url": "",
            "secret": ""
        },
        "telegram": {
            "enabled": False,
            "bot_token": "",
            "chat_id": ""
        },
        "serverchan": {
            "enabled": False,
            "send_key": ""
        },
        "bark": {
            "enabled": False,
            "server_url": "https://api.day.app",
            "device_key": ""
        }
    },
    "advanced": {
        "log_file": "ipv6-notify.log",
        "log_level": "INFO",
        "max_log_size": "10MB",
        "backup_count": 5,
        "auto_start": False,
        "minimize_to_tray": True
    }
}


def load_config(config_path="config.yaml"):
    """加载配置文件"""
    config = DEFAULT_CONFIG.copy()
    
    if os.path.exists(config_path):
        with open(config_path, "r", encoding="utf-8") as f:
            user_config = yaml.safe_load(f) or {}
        config = deep_merge(config, user_config)
    
    return config


def save_config(config, config_path="config.yaml"):
    """保存配置文件"""
    with open(config_path, "w", encoding="utf-8") as f:
        yaml.dump(config, f, allow_unicode=True, default_flow_style=False)


def deep_merge(base, override):
    """深度合并两个字典"""
    result = base.copy()
    
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    
    return result
