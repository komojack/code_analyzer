# 🔍 代码解析助手

基于 LazyLLM 的智能代码分析工具，支持多种编程语言的代码分析、安全检查、性能优化建议等功能。

## ✨ 功能特性

### 🎯 多维度分析
- **全面分析**: 代码概述、架构分析、函数/类分析、依赖关系、代码质量评估
- **安全分析**: 安全漏洞检测、敏感信息扫描、输入验证检查、权限控制分析
- **性能分析**: 性能瓶颈识别、算法复杂度分析、资源使用评估、优化建议
- **文档生成**: API文档、使用说明、参数说明、注释建议

### 🌐 多语言支持
- **Python** (.py) - 包含AST结构分析
- **JavaScript/TypeScript** (.js, .ts)
- **Java** (.java)
- **C/C++** (.c, .cpp, .h, .hpp)
- **C#** (.cs)
- **Go** (.go)
- **Rust** (.rs)
- **PHP** (.php)
- **Ruby** (.rb)
- **Swift** (.swift)
- **Kotlin** (.kt)

### 🖥️ 多种使用方式
- **命令行界面**: 支持单文件和批量目录分析
- **交互式CLI**: 提供友好的交互式命令行体验
- **Web界面**: 基于Gradio的现代化Web用户界面

## 🚀 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
```

### 使用方法

#### 1. 命令行模式

```bash
# 分析单个文件
python code_analyzer.py example.py

# 指定分析类型
python code_analyzer.py example.py security

# 分析整个目录
python code_analyzer.py ./src comprehensive --directory
```

#### 2. 交互式CLI

```bash
python code_cli.py --interactive
```

在交互式界面中可以使用以下命令：
- `analyze <文件路径> [类型]` - 分析指定文件
- `analyze-dir <目录路径> [类型]` - 分析目录中的所有代码文件
- `load <文件路径>` - 加载文件（不分析）
- `info` - 显示当前加载文件的信息
- `history` - 显示分析历史
- `help` - 显示帮助信息

#### 3. Web界面

```bash
python code_web.py
```

然后在浏览器中访问 `http://127.0.0.1:7860`

Web界面支持：
- 📁 文件上传分析
- 📝 代码文本分析
- 📚 分析历史查看
- 💾 结果保存功能

## 📊 分析类型详解

### comprehensive (全面分析)
- 代码概述和主要功能描述
- 整体架构和设计模式分析
- 函数和类的详细分析
- 依赖关系和模块导入分析
- 代码质量评估和潜在问题识别
- 优化建议和改进方向

### security (安全分析)
- 常见安全漏洞检测（SQL注入、XSS、CSRF等）
- 敏感信息泄露检查（硬编码密码、API密钥等）
- 输入验证和数据清理分析
- 权限控制和访问验证机制检查
- 加密算法和实现安全性评估
- 具体的安全改进建议

### performance (性能分析)
- 性能瓶颈识别和分析
- 算法时间和空间复杂度评估
- 资源使用情况分析（内存、CPU等）
- 并发和异步处理效率检查
- 数据库操作优化建议
- 具体的性能优化方案

### documentation (文档生成)
- API文档自动生成
- 函数和类的详细说明
- 参数和返回值文档
- 使用示例和代码片段
- 项目README内容建议
- 代码注释改进建议

## 📁 项目结构

```
代码解析助手/
├── code_analyzer.py    # 核心分析引擎
├── code_cli.py         # 命令行界面
├── code_web.py         # Web界面
├── requirements.txt    # 依赖包列表
├── README.md          # 项目文档
└── analysis_results/  # 分析结果保存目录（自动创建）
```

## 🔧 配置说明

### LLM配置
默认使用 DeepSeek-V3-1 模型，可在 `code_analyzer.py` 中的 `_get_llm()` 方法中修改：

```python
def _get_llm(self):
    return lazyllm.OnlineChatModule(source="sensenova", model="DeepSeek-V3-1")
```

### 支持的文件类型
可在 `CodeAnalyzer` 类的 `supported_extensions` 属性中添加新的文件类型：

```python
self.supported_extensions = {'.py', '.js', '.ts', '.java', '.cpp', '.c', '.h', '.hpp', '.cs', '.go', '.rs', '.php', '.rb', '.swift', '.kt'}
```

## 📝 使用示例

### 示例1：分析Python文件

```bash
python code_analyzer.py example.py comprehensive
```

输出包含：
- 代码概述和功能描述
- 类和函数分析
- 导入依赖分析
- 代码质量评估
- 优化建议

### 示例2：安全分析

```bash
python code_analyzer.py web_app.py security
```

专注于：
- 安全漏洞检测
- 敏感信息扫描
- 输入验证检查
- 安全改进建议

### 示例3：批量分析项目

```bash
python code_analyzer.py ./my_project performance --directory
```

分析整个项目的性能问题并生成报告。

## 🎨 Web界面特性

- **现代化UI**: 基于Gradio的美观界面
- **多标签页**: 文件上传、代码输入、历史记录、帮助信息
- **实时分析**: 即时显示分析进度和结果
- **结果保存**: 一键保存分析结果为Markdown文件
- **历史记录**: 查看最近的分析历史

## 🔍 高级功能

### Python AST分析
对于Python文件，提供额外的AST（抽象语法树）分析：
- 类和方法提取
- 函数参数分析
- 导入语句解析
- 变量定义识别

### 批量处理
支持目录级别的批量分析，自动扫描并分析所有支持的代码文件。

### 结果保存
分析结果自动保存为Markdown格式，包含：
- 分析时间戳
- 文件信息
- 完整的分析报告