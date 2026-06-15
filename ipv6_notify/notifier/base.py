"""通知基类"""

import logging

logger = logging.getLogger("ipv6_notify")


class BaseNotifier:
    """通知基类"""
    
    def __init__(self, config):
        self.config = config
    
    def send(self, message):
        """发送通知"""
        raise NotImplementedError
    
    def validate_config(self):
        """验证配置"""
        raise NotImplementedError
