"""
Pharos MCP Skill 安装脚本
"""
from setuptools import setup, find_packages
from pathlib import Path

# 读取README
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding='utf-8')

setup(
    name="pharos-mcp-skill",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="AI Agent区块链交互技能包 - 为Pharos Network提供标准化的MCP Skill",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/username/pharos-mcp-skill",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.10",
    install_requires=[
        "web3>=6.0.0",
        "mcp>=0.1.0",
        "eth-abi>=4.0.0",
        "aiohttp>=3.8.0",
        "python-dotenv>=0.19.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-asyncio>=0.20.0",
            "black>=22.0.0",
            "flake8>=4.0.0",
            "mypy>=0.900",
        ],
    },
    entry_points={
        "console_scripts": [
            "pharos-mcp=src.skill:main",
        ],
    },
    project_urls={
        "Bug Tracker": "https://github.com/username/pharos-mcp-skill/issues",
        "Documentation": "https://github.com/username/pharos-mcp-skill#readme",
        "Source Code": "https://github.com/username/pharos-mcp-skill",
    },
)