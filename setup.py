"""IPv6-Notify 打包脚本"""

from setuptools import setup, find_packages
from pathlib import Path

this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

setup(
    name="ipv6-notify",
    version="1.0.0",
    author="IPv6-Notify Contributors",
    author_email="your-email@example.com",
    description="IPv6公网地址变化通知工具",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/ipv6-notify",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: Microsoft :: Windows",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.8",
    install_requires=[
        "pyyaml>=6.0",
    ],
    entry_points={
        "console_scripts": [
            "ipv6-notify=ipv6_notify.__main__:main",
        ],
    },
)
