"""工具函数模块"""

import os
import sys
import subprocess
import logging

logger = logging.getLogger("ipv6_notify")


def get_application_path():
    """获取应用程序路径"""
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    else:
        return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def open_file_explorer(path):
    """在文件资源管理器中打开指定路径"""
    try:
        if sys.platform == "win32":
            os.startfile(path)
        elif sys.platform == "darwin":
            subprocess.run(["open", path], check=True)
        else:
            subprocess.run(["xdg-open", path], check=True)
    except Exception as e:
        logger.error(f"打开文件夹失败: {e}")


def get_system_info():
    """获取系统信息"""
    import platform
    
    info = {
        "platform": platform.system(),
        "platform_version": platform.version(),
        "architecture": platform.machine(),
        "python_version": platform.python_version(),
    }
    
    return info


def check_ipv6_support():
    """检查系统是否支持IPv6"""
    try:
        import socket
        sock = socket.socket(socket.AF_INET6, socket.SOCK_DGRAM)
        sock.connect(("2001:db8::", 0))
        sock.close()
        return True
    except Exception:
        return False


def format_file_size(size_bytes):
    """格式化文件大小"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} TB"
