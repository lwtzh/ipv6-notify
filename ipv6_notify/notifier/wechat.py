"""企业微信机器人通知模块"""

import json
import logging
import urllib.request

logger = logging.getLogger("ipv6_notify")


def send_wechat_work(message, config):
    """发送企业微信机器人通知"""
    webhook_url = config.get("webhook_url", "")
    
    if not webhook_url:
        raise ValueError("企业微信配置不完整: 缺少webhook_url")
    
    payload = json.dumps({
        "msgtype": "text",
        "text": {
            "content": message
        }
    }).encode("utf-8")
    
    req = urllib.request.Request(
        webhook_url,
        data=payload,
        headers={"Content-Type": "application/json"}
    )
    
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))
            if result.get("errcode") == 0:
                logger.info("企业微信通知发送成功")
            else:
                logger.error(f"企业微信通知发送失败: {result}")
                raise Exception(result.get("errmsg", "未知错误"))
    except Exception as e:
        logger.error(f"企业微信通知发送失败: {e}")
        raise
