"""配置模块测试"""

import unittest
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ipv6_notify.config import load_config, save_config, DEFAULT_CONFIG


class TestConfig(unittest.TestCase):
    """配置相关测试"""
    
    def test_default_config(self):
        """测试默认配置"""
        config = DEFAULT_CONFIG.copy()
        self.assertIn("host", config)
        self.assertIn("monitor", config)
        self.assertIn("services", config)
        self.assertIn("notifications", config)
    
    def test_load_config_not_found(self):
        """测试加载不存在的配置文件"""
        config = load_config("nonexistent.yaml")
        self.assertEqual(config, DEFAULT_CONFIG)
    
    def test_save_and_load_config(self):
        """测试保存和加载配置"""
        test_file = "test_config.yaml"
        test_config = DEFAULT_CONFIG.copy()
        test_config["host"]["name"] = "测试主机"
        
        try:
            save_config(test_config, test_file)
            loaded = load_config(test_file)
            self.assertEqual(loaded["host"]["name"], "测试主机")
        finally:
            if os.path.exists(test_file):
                os.remove(test_file)


if __name__ == "__main__":
    unittest.main()
