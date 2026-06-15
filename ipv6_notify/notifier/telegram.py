"""Telegram Bot通知模块"""

import json
import logging
import urllib.request
import urllib.parse

logger = logging.getLogger("ipv6_notify")


def send_telegram(message, config):
    """发送Telegram Bot通知"""
    bot_token = config.get("bot_token", "")
    chat_id = config.get("chat_id", "")
    
    if not bot_token or not chat_id:
        raise ValueError("Telegram配置不完整: 缺少bot_token或chat_id")
    
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    
    payload = json.dumps({
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "HTML"
    }).encode("utf-8")
    
    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json"}
    )
    
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))
            if result.get("ok"):
                logger.info("Telegram通知发送成功")
            else:
                logger.error(f"Telegram通知发送失败: {result}")
                raise Exception(result.get("description", "未知错误"))
    except Exception as e:
        logger.error(f"Telegram通知发送失败: {e}")
        raise
