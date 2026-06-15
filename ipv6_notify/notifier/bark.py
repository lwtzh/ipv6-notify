"""Bark通知模块（iOS推送）"""

import json
import logging
import urllib.request
import urllib.parse

logger = logging.getLogger("ipv6_notify")


def send_bark(message, config):
    """发送Bark通知（iOS推送）"""
    server_url = config.get("server_url", "https://api.day.app")
    device_key = config.get("device_key", "")
    
    if not device_key:
        raise ValueError("Bark配置不完整: 缺少device_key")
    
    url = f"{server_url}/{device_key}"
    
    payload = json.dumps({
        "title": "IPv6地址变化通知",
        "body": message,
        "group": "IPv6-Notify"
    }).encode("utf-8")
    
    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json"}
    )
    
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))
            if result.get("code") == 200:
                logger.info("Bark通知发送成功")
            else:
                logger.error(f"Bark通知发送失败: {result}")
                raise Exception(result.get("message", "未知错误"))
    except Exception as e:
        logger.error(f"Bark通知发送失败: {e}")
        raise
