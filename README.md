# IPv6-Notify

一款轻量级、开源的IPv6公网地址变化通知工具，帮助中国宽带用户（无公网IPv4）通过IPv6实现远程访问电脑。

## 功能特点

- **IPv6地址监控**：周期性检测本机IPv6地址变化
- **多渠道通知**：支持邮件、企业微信、钉钉、Telegram、Server酱、Bark等多种通知方式
- **场景化配置**：预设远程桌面、文件共享、SSH等多种应用场景
- **自定义端口**：支持用户自定义远程桌面等服务端口
- **开箱即用**：下载解压即可使用，无需复杂配置

## 应用场景

| 场景 | 服务 | 默认端口 | 说明 |
|------|------|----------|------|
| 远程桌面 | RDP | 3389 | Windows远程桌面连接 |
| 文件共享 | SMB | 445 | 访问家庭文件 |
| 个人网站 | HTTP | 80 | 搭建个人网站 |
| SSH | SSH | 22 | 远程命令行 |
| 游戏串流 | Sunshine | 47984 | 远程游戏 |
| 智能家居 | HomeAssistant | 8123 | 远程控制智能设备 |

## 快速开始

### 1. 下载

从 [GitHub Releases](https://github.com/lwtzh/ipv6-notify/releases) 下载最新版本。

### 2. 配置

复制 `config.yaml.example` 为 `config.yaml`，根据需要修改配置：

```yaml
# 修改主机名
host:
  name: "我的电脑"

# 启用远程桌面监控（默认端口3389）
services:
  - name: "远程桌面"
    enabled: true
    port: 3389  # 可修改为其他端口

# 启用邮件通知
notifications:
  email:
    enabled: true
    smtp_server: "smtp.qq.com"
    username: "your_email@qq.com"
    password: "your_authorization_code"
    to_addrs:
      - "your_email@qq.com"
```

### 3. 运行

```bash
# 双击运行 ipv6-notify.exe
# 或命令行运行
python -m ipv6_notify
```

## 命令行参数

```bash
ipv6-notify.exe                          # 使用默认配置运行
ipv6-notify.exe -c config.yaml          # 指定配置文件
ipv6-notify.exe --show-ip               # 显示当前IPv6地址
ipv6-notify.exe --once                  # 立即检测一次
ipv6-notify.exe --test-notify           # 测试通知功能
```

## 通知渠道配置

### 邮件通知

支持QQ邮箱、163邮箱、139邮箱等。需要开启SMTP服务并获取授权码。

```yaml
notifications:
  email:
    enabled: true
    smtp_server: "smtp.qq.com"
    smtp_port: 465
    use_ssl: true
    username: "your_email@qq.com"
    password: "your_authorization_code"
    to_addrs:
      - "your_email@qq.com"
```

### 企业微信机器人

1. 在企业微信群中添加机器人
2. 获取Webhook URL

```yaml
notifications:
  wechat_work:
    enabled: true
    webhook_url: "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=YOUR_KEY"
```

### 钉钉机器人

1. 在钉钉群中添加自定义机器人
2. 获取Webhook URL和加签密钥

```yaml
notifications:
  dingtalk:
    enabled: true
    webhook_url: "https://oapi.dingtalk.com/robot/send?access_token=YOUR_TOKEN"
    secret: "YOUR_SECRET"
```

### Telegram Bot

1. 通过 @BotFather 创建Bot
2. 获取Bot Token和Chat ID

```yaml
notifications:
  telegram:
    enabled: true
    bot_token: "YOUR_BOT_TOKEN"
    chat_id: "YOUR_CHAT_ID"
```

### Server酱

1. 访问 [sct.ftqq.com](https://sct.ftqq.com/) 注册
2. 获取SendKey

```yaml
notifications:
  serverchan:
    enabled: true
    send_key: "YOUR_SEND_KEY"
```

### Bark (iOS)

1. 在App Store下载Bark
2. 获取设备Key

```yaml
notifications:
  bark:
    enabled: true
    server_url: "https://api.day.app"
    device_key: "YOUR_DEVICE_KEY"
```

## 自定义端口

修改 `config.yaml` 中的 `port` 字段即可自定义端口：

```yaml
services:
  - name: "远程桌面"
    enabled: true
    port: 3390  # 修改为自定义端口
    protocol: "rdp"
    url_template: "[{ipv6}]:{port}"
```

## 常见问题

### Q: 为什么检测不到IPv6地址？

A: 请确保：
1. 路由器已开启IPv6
2. 运营商已分配IPv6地址
3. 系统已启用IPv6协议

### Q: 通知发送失败怎么办？

A: 请检查：
1. 网络连接是否正常
2. 通知配置是否正确
3. 邮箱授权码是否正确

### Q: 如何开机自启？

A: 有以下方式：
1. 安装包方式：安装时选择"开机自启"
2. 手动方式：将快捷方式放入 `%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup`

## 开发

### 环境要求

- Python 3.8+
- Windows 10/11

### 安装依赖

```bash
pip install -r requirements.txt
```

### 运行

```bash
python -m ipv6_notify
```

## 贡献

欢迎提交Issue和Pull Request！

## 许可证

MIT License - 详见 [LICENSE](LICENSE)

## 致谢

感谢所有贡献者和支持者！
