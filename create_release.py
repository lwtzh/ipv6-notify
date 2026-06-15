import requests
import json
import os

GITHUB_TOKEN = "ghp_"  # Will be set via environment
REPO_OWNER = "lwtzh"
REPO_NAME = "ipv6-notify"
VERSION = "v1.0.0"
RELEASE_NAME = "IPv6-Notify v1.0.0"
RELEASE_BODY = """# IPv6-Notify v1.0.0

IPv6公网地址变化通知工具，帮助中国宽带用户（无公网IPv4）通过IPv6实现远程访问家庭电脑。

## 功能特点

- IPv6地址监控：周期性检测本机IPv6地址变化
- 多渠道通知：支持邮件、企业微信、钉钉、Telegram、Server酱、Bark
- 场景化配置：预设远程桌面、文件共享、SSH等多种应用场景
- 自定义端口：支持用户自定义远程桌面等服务端口

## 下载

### Windows
- `ipv6-notify-windows.exe` - Windows可执行文件

### Linux
- `ipv6-notify-linux` - Linux可执行文件
- `ipv6-notify-linux.tar.gz` - Linux版本（含依赖）

### 源码
- `ipv6-notify-1.0.0.tar.gz` - 源码包

## 快速开始

### Windows
1. 下载 `ipv6-notify-windows.exe`
2. 复制 `config.yaml.example` 为 `config.yaml`
3. 编辑配置文件，配置通知渠道
4. 运行 `ipv6-notify-windows.exe --show-ip`

### Linux
1. 下载并解压 `ipv6-notify-linux.tar.gz`
2. 运行 `./ipv6-notify-linux --show-ip`

### 从源码安装
```bash
pip install -r requirements.txt
python -m ipv6_notify --show-ip
```

## 配置示例

```yaml
host:
  name: "家庭电脑"

services:
  - name: "远程桌面"
    enabled: true
    port: 3389

notifications:
  email:
    enabled: true
    smtp_server: "smtp.qq.com"
    username: "your_email@qq.com"
    password: "your_authorization_code"
    to_addrs:
      - "your_email@qq.com"
```

## 文档

- [安装指南](docs/安装指南.md)
- [配置说明](docs/配置说明.md)
- [应用场景](docs/应用场景.md)

## 许可证

MIT License
"""

def create_release(token):
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json"
    }
    
    release_data = {
        "tag_name": VERSION,
        "name": RELEASE_NAME,
        "body": RELEASE_BODY,
        "draft": False,
        "prerelease": False
    }
    
    url = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/releases"
    response = requests.post(url, headers=headers, json=release_data)
    
    if response.status_code == 201:
        release = response.json()
        print(f"Release created: {release['html_url']}")
        return release["id"], release["upload_url"]
    else:
        print(f"Error creating release: {response.status_code}")
        print(response.text)
        return None, None

def upload_asset(upload_url, file_path, token):
    headers = {
        "Authorization": f"token {token}",
        "Content-Type": "application/octet-stream"
    }
    
    filename = os.path.basename(file_path)
    url = f"{upload_url}?name={filename}"
    
    with open(file_path, "rb") as f:
        response = requests.post(url, headers=headers, data=f)
    
    if response.status_code == 201:
        print(f"Uploaded: {filename}")
        return True
    else:
        print(f"Error uploading {filename}: {response.status_code}")
        print(response.text)
        return False

if __name__ == "__main__":
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print("Please set GITHUB_TOKEN environment variable")
        exit(1)
    
    release_id, upload_url = create_release(token)
    if release_id:
        print(f"Release ID: {release_id}")
        print(f"Upload URL: {upload_url}")
