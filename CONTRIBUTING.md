# 贡献指南

感谢您对Pharos MCP Skill项目的关注！我们欢迎任何形式的贡献。

## 如何贡献

### 1. 报告Bug

如果您发现了Bug，请通过以下方式报告：

1. 在GitHub Issues中创建一个新的Issue
2. 使用Bug报告模板
3. 提供详细的重现步骤和错误信息

### 2. 提交功能请求

如果您有新的功能想法：

1. 在GitHub Issues中创建一个新的Issue
2. 使用功能请求模板
3. 详细描述功能需求和使用场景

### 3. 提交代码

#### 开发环境设置

1. Fork项目仓库
2. 克隆您的Fork：
   ```bash
   git clone https://github.com/your-username/pharos-mcp-skill.git
   cd pharos-mcp-skill
   ```

3. 创建虚拟环境：
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # 或
   venv\Scripts\activate  # Windows
   ```

4. 安装开发依赖：
   ```bash
   pip install -r requirements.txt
   pip install -e ".[dev]"
   ```

5. 创建分支：
   ```bash
   git checkout -b feature/your-feature-name
   ```

#### 开发规范

1. **代码风格**：
   - 使用Python 3.10+特性
   - 遵循PEP 8规范
   - 使用类型注解
   - 编写清晰的文档字符串

2. **提交信息**：
   - 使用Conventional Commits格式
   - 示例：
     ```
     feat: add new feature
     fix: resolve bug issue
     docs: update documentation
     style: code style changes
     refactor: code refactoring
     test: add tests
     chore: maintenance tasks
     ```

3. **测试**：
   - 为新功能编写测试
   - 确保所有测试通过：
     ```bash
     pytest tests/ -v
     ```

4. **文档**：
   - 更新相关文档
   - 添加使用示例

#### 提交Pull Request

1. 推送您的分支：
   ```bash
   git push origin feature/your-feature-name
   ```

2. 在GitHub中创建Pull Request
3. 填写PR描述，说明修改内容
4. 等待代码审查

### 4. 代码审查

所有PR都需要经过代码审查。审查者会检查：

- 代码质量
- 测试覆盖
- 文档完整性
- 性能影响
- 安全性

## 开发指南

### 项目结构

```
pharos-mcp-skill/
├── src/                    # 源代码
│   ├── __init__.py
│   ├── skill.py           # MCP Skill主入口
│   ├── blockchain.py      # 区块链交互模块
│   ├── defi.py            # DeFi交互模块
│   ├── ai_analyzer.py     # AI分析模块
│   ├── config.py          # 配置管理
│   ├── logging_config.py  # 日志配置
│   ├── cache.py           # 缓存模块
│   ├── rate_limiter.py    # 速率限制
│   └── validation.py      # 输入验证
├── tests/                  # 测试代码
├── examples/               # 使用示例
├── docs/                   # 文档
└── .github/                # GitHub配置
```

### 添加新功能

1. 在`src/`目录下创建新模块
2. 在`__init__.py`中导出
3. 编写测试用例
4. 更新文档
5. 提交PR

### 修复Bug

1. 创建Issue描述Bug
2. 创建修复分支
3. 编写测试用例（如果适用）
4. 修复Bug
5. 提交PR并关联Issue

## 行为准则

### 我们承诺

- 使用包容性语言
- 尊重不同观点和经验
- 接受建设性批评
- 关注对社区最有利的事情

### 不可接受的行为

- 使用性暗示的语言或图像
- 恶意评论或人身攻击
- 公开或私下的骚扰
- 发布他人的私人信息

## 联系方式

如有任何问题，请通过以下方式联系我们：

- GitHub Issues: https://github.com/your-username/pharos-mcp-skill/issues
- Email: your.email@example.com

感谢您的贡献！