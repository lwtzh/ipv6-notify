"""钉钉机器人通知模块"""

import json
import time
import hmac
import hashlib
import base64
import logging
import urllib.request
import urllib.parse

logger = logging.getLogger("ipv6_notify")


def send_dingtalk(message, config):
    """发送钉钉机器人通知"""
    webhook_url = config.get("webhook_url", "")
    secret = config.get("secret", "")
    
    if not webhook_url:
        raise ValueError("钉钉配置不完整: 缺少webhook_url")
    
    if secret:
        timestamp = str(round(time.time() * 1000))
        string_to_sign = f"{timestamp}\n{secret}"
        hmac_code = hmac.new(
            secret.encode("utf-8"),
            string_to_sign.encode("utf-8"),
            digestmod=hashlib.sha256
        ).digest()
        sign = urllib.parse.quote_plus(base64.b64encode(hmac_code))
        webhook_url = f"{webhook_url}&timestamp={timestamp}&sign={sign}"
    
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
                logger.info("钉钉通知发送成功")
            else:
                logger.error(f"钉钉通知发送失败: {result}")
                raise Exception(result.get("errmsg", "未知错误"))
    except Exception as e:
        logger.error(f"钉钉通知发送失败: {e}")
        raise
