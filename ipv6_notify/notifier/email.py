"""邮件通知模块"""

import smtplib
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

logger = logging.getLogger("ipv6_notify")


def send_email(message, config):
    """发送邮件通知"""
    smtp_server = config.get("smtp_server", "smtp.qq.com")
    smtp_port = config.get("smtp_port", 465)
    use_ssl = config.get("use_ssl", True)
    username = config.get("username", "")
    password = config.get("password", "")
    from_addr = config.get("from_addr", username)
    to_addrs = config.get("to_addrs", [])
    
    if not username or not password:
        raise ValueError("邮件配置不完整: 缺少用户名或密码")
    
    if not to_addrs:
        raise ValueError("邮件配置不完整: 缺少收件人地址")
    
    msg = MIMEMultipart()
    msg["From"] = from_addr
    msg["To"] = ", ".join(to_addrs)
    msg["Subject"] = "IPv6地址变化通知"
    msg.attach(MIMEText(message, "plain", "utf-8"))
    
    try:
        if use_ssl:
            server = smtplib.SMTP_SSL(smtp_server, smtp_port, timeout=30)
        else:
            server = smtplib.SMTP(smtp_server, smtp_port, timeout=30)
            server.starttls()
        
        server.login(username, password)
        server.sendmail(from_addr, to_addrs, msg.as_string())
        server.quit()
        
        logger.info("邮件发送成功")
    except Exception as e:
        logger.error(f"邮件发送失败: {e}")
        raise
