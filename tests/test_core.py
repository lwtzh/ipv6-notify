"""核心模块测试"""

import unittest
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ipv6_notify.core import get_ipv6_address, load_stored_ipv6, save_ipv6


class TestIPv6Address(unittest.TestCase):
    """IPv6地址相关测试"""
    
    def test_get_ipv6_address(self):
        """测试获取IPv6地址"""
        addr = get_ipv6_address()
        if addr:
            self.assertIn(":", addr)
            self.assertNotIn("fe80", addr)
    
    def test_load_stored_ipv6_not_found(self):
        """测试加载不存在的IPv6文件"""
        result = load_stored_ipv6("nonexistent.txt")
        self.assertIsNone(result)
    
    def test_save_and_load_ipv6(self):
        """测试保存和加载IPv6地址"""
        test_file = "test_ipv6.txt"
        test_addr = "240e:388:1234:5678::1"
        
        try:
            save_ipv6(test_addr, test_file)
            loaded = load_stored_ipv6(test_file)
            self.assertEqual(loaded, test_addr)
        finally:
            if os.path.exists(test_file):
                os.remove(test_file)


if __name__ == "__main__":
    unittest.main()
