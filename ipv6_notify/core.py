"""核心逻辑模块：IPv6地址获取、检测和通知"""

import socket
import time
import logging
import subprocess
import re
from datetime import datetime
from pathlib import Path

logger = logging.getLogger("ipv6_notify")


def get_ipv6_address():
    """获取本机全局单播IPv6地址"""
    try:
        sock = socket.socket(socket.AF_INET6, socket.SOCK_DGRAM)
        sock.connect(("2001:db8::", 0))
        addr = sock.getsockname()[0]
        sock.close()
        
        if addr and not addr.startswith("::") and "fe80" not in addr:
            return addr
    except Exception as e:
        logger.debug(f"socket方式获取IPv6失败: {e}")
    
    try:
        result = subprocess.run(
            ["netsh", "interface", "ipv6", "show", "addresses"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore"
        )
        
        lines = result.stdout.split("\n")
        for i, line in enumerate(lines):
            if "地址" in line or "Address" in line:
                if i + 1 < len(lines):
                    addr_line = lines[i + 1].strip()
                    if re.match(r"^[a-fA-F0-9:]+$", addr_line) and ":" in addr_line:
                        if not addr_line.startswith("fe80"):
                            return addr_line
    except Exception as e:
        logger.debug(f"netsh方式获取IPv6失败: {e}")
    
    return None


def get_ipv6_prefix(ipv6_addr, prefix_len=64):
    """获取IPv6前缀"""
    if not ipv6_addr:
        return None
    
    addr_parts = ipv6_addr.split(":")
    prefix_parts = []
    bits_remaining = prefix_len
    
    for part in addr_parts:
        if bits_remaining <= 0:
            break
        prefix_parts.append(part)
        bits_remaining -= 16
    
    return ":".join(prefix_parts) + "::"


def load_stored_ipv6(file_path="ipv6.txt"):
    """加载存储的IPv6地址"""
    try:
        with open(file_path, "r") as f:
            return f.read().strip()
    except FileNotFoundError:
        return None


def save_ipv6(ipv6_addr, file_path="ipv6.txt"):
    """保存IPv6地址"""
    with open(file_path, "w") as f:
        f.write(ipv6_addr)


class IPv6Monitor:
    """IPv6地址监控器"""
    
    def __init__(self, config):
        self.config = config
        self.host_name = config.get("host", {}).get("name", "家庭电脑")
        self.interval = config.get("monitor", {}).get("interval", 300)
        self.services = config.get("services", [])
        self.notifications = config.get("notifications", {})
        self.running = False
        
    def check_once(self):
        """执行一次检测"""
        current_ip = get_ipv6_address()
        if not current_ip:
            logger.error("无法获取IPv6地址")
            return
        
        stored_ip = load_stored_ipv6()
        
        if current_ip != stored_ip:
            logger.info(f"IPv6地址变化: {stored_ip} -> {current_ip}")
            self.send_notifications(current_ip, stored_ip)
            save_ipv6(current_ip)
        else:
            logger.info(f"IPv6地址未变化: {current_ip}")
    
    def run(self):
        """启动监控循环"""
        self.running = True
        logger.info(f"IPv6-Notify 启动 - 主机名: {self.host_name}")
        logger.info(f"检测间隔: {self.interval}秒")
        
        self.check_once()
        
        while self.running:
            try:
                time.sleep(self.interval)
                self.check_once()
            except KeyboardInterrupt:
                logger.info("收到停止信号，正在退出...")
                self.running = False
            except Exception as e:
                logger.error(f"检测过程出错: {e}")
                time.sleep(60)
    
    def send_notifications(self, new_ip, old_ip=None):
        """发送所有启用的通知"""
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        for service in self.services:
            if not service.get("enabled", False):
                continue
            
            service_name = service.get("name", "未知服务")
            port = service.get("port")
            url_template = service.get("url_template", "[{ipv6}]:{port}")
            
            if port:
                access_url = url_template.format(ipv6=new_ip, port=port)
            else:
                access_url = url_template.format(ipv6=new_ip)
            
            message = self._format_message(
                service_name=service_name,
                new_ip=new_ip,
                old_ip=old_ip,
                port=port,
                access_url=access_url,
                time=now
            )
            
            self._send_all_notifiers(message)
    
    def _format_message(self, service_name, new_ip, old_ip, port, access_url, time):
        """格式化通知消息"""
        lines = [
            f"📢 IPv6地址变化通知 - {service_name}",
            "",
            f"主机名: {self.host_name}",
            f"时间: {time}",
        ]
        
        if old_ip:
            if port:
                lines.append(f"旧地址: [{old_ip}]:{port}")
                lines.append(f"新地址: [{new_ip}]:{port}")
            else:
                lines.append(f"旧地址: {old_ip}")
                lines.append(f"新地址: {new_ip}")
        else:
            if port:
                lines.append(f"地址: [{new_ip}]:{port}")
            else:
                lines.append(f"地址: {new_ip}")
        
        lines.extend([
            "",
            f"远程访问地址: {access_url}",
        ])
        
        if service_name == "远程桌面":
            lines.append("")
            lines.append("💡 提示: 使用Windows远程桌面连接(mstsc)输入以上地址即可访问")
        elif service_name == "SSH":
            lines.append("")
            lines.append("💡 提示: 使用SSH客户端(如PuTTY)连接以上地址")
        elif "http" in str(port) or service_name == "个人网站":
            lines.append("")
            lines.append("💡 提示: 在浏览器中输入以上地址即可访问")
        
        return "\n".join(lines)
    
    def _send_all_notifiers(self, message):
        """发送到所有启用的通知渠道"""
        from .notifier import (
            send_email,
            send_wechat_work,
            send_dingtalk,
            send_telegram,
            send_serverchan,
            send_bark
        )
        
        notifiers = {
            "email": send_email,
            "wechat_work": send_wechat_work,
            "dingtalk": send_dingtalk,
            "telegram": send_telegram,
            "serverchan": send_serverchan,
            "bark": send_bark,
        }
        
        for name, send_func in notifiers.items():
            config = self.notifications.get(name, {})
            if config.get("enabled", False):
                try:
                    send_func(message, config)
                    logger.info(f"{name} 通知发送成功")
                except Exception as e:
                    logger.error(f"{name} 通知发送失败: {e}")
    
    def test_notify(self):
        """测试通知功能"""
        logger.info("测试通知功能...")
        
        test_ip = "240e:388:1234:5678::abcd"
        self.send_notifications(test_ip, None)
        
        logger.info("测试通知已发送")
