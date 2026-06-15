"""IPv6-Notify 入口点"""

import sys
import os
import socket
import time
import logging
import subprocess
import re
import json
import smtplib
import urllib.request
import urllib.parse
from datetime import datetime
from logging.handlers import RotatingFileHandler
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def get_base_path():
    if getattr(sys, 'frozen', False):
        return sys._MEIPASS
    return os.path.dirname(os.path.abspath(__file__))

def setup_logger(log_file="ipv6-notify.log", log_level="INFO"):
    logger = logging.getLogger("ipv6_notify")
    if logger.handlers:
        return logger
    level = getattr(logging, log_level.upper(), logging.INFO)
    logger.setLevel(level)
    formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s", datefmt="%Y-%m-%d %H:%M:%S")
    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    if log_file:
        file_handler = RotatingFileHandler(log_file, maxBytes=10*1024*1024, backupCount=5, encoding="utf-8")
        file_handler.setLevel(level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    return logger

logger = logging.getLogger("ipv6_notify")

def get_ipv6_address():
    try:
        sock = socket.socket(socket.AF_INET6, socket.SOCK_DGRAM)
        sock.connect(("2001:db8::", 0))
        addr = sock.getsockname()[0]
        sock.close()
        if addr and not addr.startswith("::") and "fe80" not in addr:
            return addr
    except Exception:
        pass
    try:
        result = subprocess.run(["netsh", "interface", "ipv6", "show", "addresses"], capture_output=True, text=True, encoding="utf-8", errors="ignore")
        lines = result.stdout.split("\n")
        for i, line in enumerate(lines):
            if "Address" in line:
                if i + 1 < len(lines):
                    addr_line = lines[i + 1].strip()
                    if re.match(r"^[a-fA-F0-9:]+$", addr_line) and ":" in addr_line:
                        if not addr_line.startswith("fe80"):
                            return addr_line
    except Exception:
        pass
    return None

def load_stored_ipv6(file_path="ipv6.txt"):
    try:
        with open(file_path, "r") as f:
            return f.read().strip()
    except FileNotFoundError:
        return None

def save_ipv6(ipv6_addr, file_path="ipv6.txt"):
    with open(file_path, "w") as f:
        f.write(ipv6_addr)

def load_config(config_path="config.yaml"):
    try:
        import yaml
        with open(config_path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    except Exception:
        return {"host": {"name": "Home PC"}, "monitor": {"interval": 300}, "services": [{"name": "RDP", "enabled": True, "port": 3389}], "notifications": {}}

def send_email(message, config):
    smtp_server = config.get("smtp_server", "smtp.qq.com")
    smtp_port = config.get("smtp_port", 465)
    use_ssl = config.get("use_ssl", True)
    username = config.get("username", "")
    password = config.get("password", "")
    from_addr = config.get("from_addr", username)
    to_addrs = config.get("to_addrs", [])
    if not username or not password or not to_addrs:
        raise ValueError("Email config incomplete")
    msg = MIMEMultipart()
    msg["From"] = from_addr
    msg["To"] = ", ".join(to_addrs)
    msg["Subject"] = "IPv6 Address Change Notification"
    msg.attach(MIMEText(message, "plain", "utf-8"))
    if use_ssl:
        server = smtplib.SMTP_SSL(smtp_server, smtp_port, timeout=30)
    else:
        server = smtplib.SMTP(smtp_server, smtp_port, timeout=30)
        server.starttls()
    server.login(username, password)
    server.sendmail(from_addr, to_addrs, msg.as_string())
    server.quit()

def send_wechat_work(message, config):
    webhook_url = config.get("webhook_url", "")
    if not webhook_url:
        raise ValueError("WeChat Work webhook URL not configured")
    payload = json.dumps({"msgtype": "text", "text": {"content": message}}).encode("utf-8")
    req = urllib.request.Request(webhook_url, data=payload, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.loads(response.read().decode("utf-8"))
        if result.get("errcode") != 0:
            raise Exception(result.get("errmsg", "Failed"))

def send_dingtalk(message, config):
    webhook_url = config.get("webhook_url", "")
    if not webhook_url:
        raise ValueError("DingTalk webhook URL not configured")
    payload = json.dumps({"msgtype": "text", "text": {"content": message}}).encode("utf-8")
    req = urllib.request.Request(webhook_url, data=payload, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.loads(response.read().decode("utf-8"))
        if result.get("errcode") != 0:
            raise Exception(result.get("errmsg", "Failed"))

def send_telegram(message, config):
    bot_token = config.get("bot_token", "")
    chat_id = config.get("chat_id", "")
    if not bot_token or not chat_id:
        raise ValueError("Telegram config incomplete")
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = json.dumps({"chat_id": chat_id, "text": message}).encode("utf-8")
    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.loads(response.read().decode("utf-8"))
        if not result.get("ok"):
            raise Exception(result.get("description", "Failed"))

def send_serverchan(message, config):
    send_key = config.get("send_key", "")
    if not send_key:
        raise ValueError("ServerChan send key not configured")
    url = f"https://sctapi.ftqq.com/{send_key}.send"
    data = urllib.parse.urlencode({"title": "IPv6 Address Change", "desp": message}).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/x-www-form-urlencoded"})
    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.loads(response.read().decode("utf-8"))
        if result.get("code") != 0:
            raise Exception(result.get("message", "Failed"))

def send_bark(message, config):
    server_url = config.get("server_url", "https://api.day.app")
    device_key = config.get("device_key", "")
    if not device_key:
        raise ValueError("Bark device key not configured")
    url = f"{server_url}/{device_key}"
    payload = json.dumps({"title": "IPv6 Address Change", "body": message}).encode("utf-8")
    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.loads(response.read().decode("utf-8"))
        if result.get("code") != 200:
            raise Exception(result.get("message", "Failed"))

def format_message(host_name, service_name, new_ip, old_ip, port, access_url, timestamp):
    lines = [f"IPv6 Address Change - {service_name}", "", f"Host: {host_name}", f"Time: {timestamp}"]
    if old_ip:
        lines.append(f"Old: [{old_ip}]:{port}" if port else f"Old: {old_ip}")
        lines.append(f"New: [{new_ip}]:{port}" if port else f"New: {new_ip}")
    else:
        lines.append(f"Address: [{new_ip}]:{port}" if port else f"Address: {new_ip}")
    lines.extend(["", f"Access URL: {access_url}"])
    if service_name == "RDP":
        lines.extend(["", "Tip: Use mstsc to connect"])
    elif service_name == "SSH":
        lines.extend(["", "Tip: Use SSH client to connect"])
    return "\n".join(lines)

def main():
    import argparse
    parser = argparse.ArgumentParser(description="IPv6-Notify: IPv6 Address Change Notification Tool")
    parser.add_argument("-c", "--config", default="config.yaml")
    parser.add_argument("--show-ip", action="store_true")
    parser.add_argument("--once", action="store_true")
    parser.add_argument("--test-notify", action="store_true")
    parser.add_argument("-v", "--version", action="version", version="IPv6-Notify 1.0.0")
    args = parser.parse_args()
    
    if args.show_ip:
        ip = get_ipv6_address()
        print(f"IPv6 Address: {ip}" if ip else "No IPv6 address detected")
        return 0
    
    config = load_config(args.config)
    setup_logger(
        log_file=config.get("advanced", {}).get("log_file", "ipv6-notify.log"),
        log_level=config.get("advanced", {}).get("log_level", "INFO")
    )
    
    host_name = config.get("host", {}).get("name", "Home PC")
    interval = config.get("monitor", {}).get("interval", 300)
    services = config.get("services", [])
    notifications = config.get("notifications", {})
    
    def check_once():
        current_ip = get_ipv6_address()
        if not current_ip:
            logger.error("Cannot get IPv6 address")
            return
        stored_ip = load_stored_ipv6()
        if current_ip != stored_ip:
            logger.info(f"IPv6 changed: {stored_ip} -> {current_ip}")
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            for service in services:
                if not service.get("enabled", False):
                    continue
                service_name = service.get("name", "Unknown")
                port = service.get("port")
                url_template = service.get("url_template", "[{ipv6}]:{port}")
                access_url = url_template.format(ipv6=current_ip, port=port) if port else url_template.format(ipv6=current_ip)
                message = format_message(host_name, service_name, current_ip, stored_ip, port, access_url, now)
                notifiers = {"email": send_email, "wechat_work": send_wechat_work, "dingtalk": send_dingtalk, "telegram": send_telegram, "serverchan": send_serverchan, "bark": send_bark}
                for name, func in notifiers.items():
                    nconfig = notifications.get(name, {})
                    if nconfig.get("enabled", False):
                        try:
                            func(message, nconfig)
                            logger.info(f"{name} notification sent")
                        except Exception as e:
                            logger.error(f"{name} failed: {e}")
            save_ipv6(current_ip)
        else:
            logger.info(f"IPv6 unchanged: {current_ip}")
    
    if args.test_notify:
        logger.info("Testing notifications...")
        ip = get_ipv6_address() or "240e:388:1234:5678::abcd"
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        for service in services:
            if service.get("enabled", False):
                message = format_message(host_name, service.get("name", "Test"), ip, None, service.get("port"), f"[{ip}]:{service.get('port')}", now)
                notifiers = {"email": send_email, "wechat_work": send_wechat_work, "dingtalk": send_dingtalk, "telegram": send_telegram, "serverchan": send_serverchan, "bark": send_bark}
                for name, func in notifiers.items():
                    nconfig = notifications.get(name, {})
                    if nconfig.get("enabled", False):
                        try:
                            func(message, nconfig)
                            logger.info(f"{name} test sent")
                        except Exception as e:
                            logger.error(f"{name} test failed: {e}")
        return 0
    
    if args.once:
        check_once()
        return 0
    
    logger.info(f"IPv6-Notify started - Host: {host_name}, Interval: {interval}s")
    check_once()
    while True:
        try:
            time.sleep(interval)
            check_once()
        except KeyboardInterrupt:
            logger.info("Stopping...")
            break
        except Exception as e:
            logger.error(f"Error: {e}")
            time.sleep(60)
    return 0

if __name__ == "__main__":
    sys.exit(main())
