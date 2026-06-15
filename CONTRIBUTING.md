# 贡献指南

感谢你对 IPv6-Notify 项目的关注！我们欢迎各种形式的贡献。

## 如何贡献

### 报告Bug

如果你发现了Bug，请通过 [GitHub Issues](https://github.com/your-username/ipv6-notify/issues) 报告，并包含以下信息：

1. 问题描述
2. 复现步骤
3. 期望行为
4. 实际行为
5. 系统环境（Windows版本、Python版本等）
6. 相关日志

### 提交新功能

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/your-feature`)
3. 提交更改 (`git commit -m 'Add some feature'`)
4. 推送到分支 (`git push origin feature/your-feature`)
5. 创建 Pull Request

### 代码规范

- 遵循 PEP 8 Python代码规范
- 添加必要的注释和文档
- 确保代码通过测试

## 开发环境设置

```bash
# 克隆项目
git clone https://github.com/your-username/ipv6-notify.git
cd ipv6-notify

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt

# 运行
python -m ipv6_notify
```

## 提交Pull Request

1. 确保代码符合项目规范
2. 更新相关文档
3. 添加必要的测试
4. 在PR描述中说明修改内容

## 问题反馈

如有任何问题，请通过以下方式联系：

- GitHub Issues: [项目Issues页面](https://github.com/your-username/ipv6-notify/issues)
- Email: your-email@example.com

感谢你的贡献！
