"""服务场景定义"""

# 预定义的服务场景
PREDEFINED_SERVICES = {
    "rdp": {
        "name": "远程桌面",
        "port": 3389,
        "protocol": "rdp",
        "url_template": "[{ipv6}]:{port}",
        "description": "Windows远程桌面连接",
        "tips": "使用Windows远程桌面连接(mstsc)输入以上地址即可访问"
    },
    "smb": {
        "name": "文件共享",
        "port": 445,
        "protocol": "smb",
        "url_template": "\\\\[{ipv6}]",
        "description": "SMB文件共享",
        "tips": "在资源管理器中输入以上路径即可访问共享文件"
    },
    "http": {
        "name": "个人网站",
        "port": 80,
        "protocol": "http",
        "url_template": "http://[{ipv6}]",
        "description": "HTTP网站",
        "tips": "在浏览器中输入以上地址即可访问"
    },
    "https": {
        "name": "HTTPS网站",
        "port": 443,
        "protocol": "https",
        "url_template": "https://[{ipv6}]",
        "description": "HTTPS网站",
        "tips": "在浏览器中输入以上地址即可访问"
    },
    "ssh": {
        "name": "SSH",
        "port": 22,
        "protocol": "ssh",
        "url_template": "ssh://[{ipv6}]:{port}",
        "description": "SSH远程命令行",
        "tips": "使用SSH客户端(如PuTTY)连接以上地址"
    },
    "sunshine": {
        "name": "游戏串流",
        "port": 47984,
        "protocol": "tcp",
        "url_template": "[{ipv6}]:{port}",
        "description": "Sunshine/Moonlight游戏串流",
        "tips": "在Moonlight客户端中输入以上地址即可串流游戏"
    },
    "qbittorrent": {
        "name": "下载管理",
        "port": 8080,
        "protocol": "http",
        "url_template": "http://[{ipv6}]:{port}",
        "description": "qBittorrent WebUI",
        "tips": "在浏览器中输入以上地址即可管理下载任务"
    },
    "plex": {
        "name": "媒体服务",
        "port": 32400,
        "protocol": "http",
        "url_template": "http://[{ipv6}]:{port}",
        "description": "Plex媒体服务器",
        "tips": "在Plex客户端中输入以上地址即可访问媒体库"
    },
    "homeassistant": {
        "name": "智能家居",
        "port": 8123,
        "protocol": "http",
        "url_template": "http://[{ipv6}]:{port}",
        "description": "Home Assistant智能家居",
        "tips": "在浏览器中输入以上地址即可控制智能设备"
    },
    "printer": {
        "name": "远程打印",
        "port": 9100,
        "protocol": "tcp",
        "url_template": "[{ipv6}]:{port}",
        "description": "远程打印服务",
        "tips": "配置打印机时使用以上地址"
    }
}


def get_service_by_name(name):
    """根据名称获取服务配置"""
    for key, service in PREDEFINED_SERVICES.items():
        if service["name"] == name:
            return service
    return None


def get_service_by_protocol(protocol):
    """根据协议获取服务配置"""
    for key, service in PREDEFINED_SERVICES.items():
        if service["protocol"] == protocol:
            return service
    return None


def list_services():
    """列出所有预定义服务"""
    return PREDEFINED_SERVICES
