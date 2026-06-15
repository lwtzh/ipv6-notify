"""Server酱通知模块"""

import json
import logging
import urllib.request
import urllib.parse

logger = logging.getLogger("ipv6_notify")


def send_serverchan(message, config):
    """发送Server酱通知（微信推送）"""
    send_key = config.get("send_key", "")
    
    if not send_key:
        raise ValueError("Server酱配置不完整: 缺少send_key")
    
    url = f"https://sctapi.ftqq.com/{send_key}.send"
    
    data = urllib.parse.urlencode({
        "title": "IPv6地址变化通知",
        "desp": message
    }).encode("utf-8")
    
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))
            if result.get("code") == 0:
                logger.info("Server酱通知发送成功")
            else:
                logger.error(f"Server酱通知发送失败: {result}")
                raise Exception(result.get("message", "未知错误"))
    except Exception as e:
        logger.error(f"Server酱通知发送失败: {e}")
        raise
