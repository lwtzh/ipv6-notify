"""通知模块"""

from .email import send_email
from .wechat import send_wechat_work
from .dingtalk import send_dingtalk
from .telegram import send_telegram
from .serverchan import send_serverchan
from .bark import send_bark

__all__ = [
    "send_email",
    "send_wechat_work",
    "send_dingtalk",
    "send_telegram",
    "send_serverchan",
    "send_bark",
]
