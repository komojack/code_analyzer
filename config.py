import os
from pathlib import Path

# 应用基本信息
APP_NAME = "代码解析助手"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "基于LazyLLM的智能代码分析工具"

# 项目根目录
PROJECT_ROOT = Path(__file__).parent

# LLM配置
LLM_CONFIG = {
    "source": "sensenova",  # LLM提供商
    "model": "DeepSeek-V3-1",  # 模型名称
    "temperature": 0.1,  # 温度参数（控制输出随机性）
    "max_tokens": 8192,  # 最大输出token数
}

# 支持的文件类型
SUPPORTED_EXTENSIONS = {
    '.py',      # Python
    '.js',      # JavaScript
    '.ts',      # TypeScript
    '.java',    # Java
    '.cpp',     # C++
    '.c',       # C
    '.h',       # C/C++ Header
    '.hpp',     # C++ Header
    '.cs',      # C#
    '.go',      # Go
    '.rs',      # Rust
    '.php',     # PHP
    '.rb',      # Ruby
    '.swift',   # Swift
    '.kt',      # Kotlin
}

# 分析类型配置
ANALYSIS_TYPES = {
    "comprehensive": {
        "name": "全面分析",
        "description": "代码概述、架构分析、函数/类分析、依赖关系、代码质量评估",
        "icon": "🔍"
    },
    "security": {
        "name": "安全分析",
        "description": "安全漏洞检测、敏感信息扫描、输入验证检查",
        "icon": "🔒"
    },
    "performance": {
        "name": "性能分析",
        "description": "性能瓶颈识别、算法复杂度分析、优化建议",
        "icon": "⚡"
    },
    "documentation": {
        "name": "文档生成",
        "description": "API文档、使用说明、参数说明、注释建议",
        "icon": "📚"
    }
}

# 文件大小限制（字节）
MAX_FILE_SIZE = 1024 * 1024  # 1MB

# 输出配置
OUTPUT_CONFIG = {
    "results_dir": "analysis_results",  # 结果保存目录
    "max_history": 100,  # 最大历史记录数
    "auto_save": True,   # 是否自动保存结果
}

# Web界面配置
WEB_CONFIG = {
    "host": "127.0.0.1",
    "port": 7860,
    "share": False,
    "theme": "default",
    "title": "代码解析助手",
    "description": "基于LazyLLM的智能代码分析工具",
}

# CLI配置
CLI_CONFIG = {
    "prompt": "🔍 Code Analyzer> ",
    "banner_width": 60,
    "show_banner": True,
    "auto_save": True,
}

# 日志配置
LOG_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "file": "code_analyzer.log",
    "max_size": 10 * 1024 * 1024,  # 10MB
    "backup_count": 5,
}

# 缓存配置
CACHE_CONFIG = {
    "enabled": True,
    "dir": ".cache",
    "max_size": 100 * 1024 * 1024,  # 100MB
    "ttl": 3600,  # 1小时
}

# 安全配置
SECURITY_CONFIG = {
    "max_file_size": MAX_FILE_SIZE,
    "allowed_extensions": SUPPORTED_EXTENSIONS,
    "scan_timeout": 300,  # 5分钟
    "max_concurrent_scans": 5,
}

# 性能配置
PERFORMANCE_CONFIG = {
    "chunk_size": 1024,  # 文件读取块大小
    "max_workers": 4,    # 最大工作线程数
    "timeout": 300,      # 分析超时时间（秒）
}

# 提示词模板配置
PROMPT_TEMPLATES = {
    "comprehensive": {
        "system": "你是一位资深的代码分析专家。",
        "instruction": """请对提供的代码进行全面分析，包括：
1. **代码概述**：简要描述代码的主要功能和用途
2. **架构分析**：分析代码的整体架构和设计模式
3. **函数/类分析**：列出主要的函数和类，说明其功能
4. **依赖关系**：分析代码的依赖关系和导入模块
5. **代码质量**：评估代码质量，指出潜在问题
6. **优化建议**：提供代码优化和改进建议
7. **安全性分析**：识别潜在的安全风险

请用中文回答，结构清晰，重点突出。"""
    },
    
    "security": {
        "system": "你是一位代码安全专家。",
        "instruction": """请专门分析代码中的安全问题：
1. **安全漏洞**：识别常见的安全漏洞（如SQL注入、XSS、CSRF等）
2. **敏感信息**：检查是否有硬编码的密码、API密钥等敏感信息
3. **输入验证**：分析输入验证和数据清理是否充分
4. **权限控制**：检查访问控制和权限验证机制
5. **加密使用**：评估加密算法和实现的安全性
6. **安全建议**：提供具体的安全改进建议"""
    },
    
    "performance": {
        "system": "你是一位性能优化专家。",
        "instruction": """请专门分析代码的性能问题：
1. **性能瓶颈**：识别可能的性能瓶颈
2. **算法复杂度**：分析时间和空间复杂度
3. **资源使用**：评估内存、CPU等资源使用情况
4. **并发处理**：分析并发和异步处理的效率
5. **数据库操作**：检查数据库查询和操作的效率
6. **优化建议**：提供具体的性能优化建议"""
    },
    
    "documentation": {
        "system": "你是一位技术文档专家。",
        "instruction": """请为代码生成详细的文档：
1. **API文档**：为函数和类生成API文档
2. **使用说明**：编写代码的使用方法和示例
3. **参数说明**：详细说明函数参数和返回值
4. **注释建议**：建议添加的代码注释
5. **README内容**：生成项目README的相关内容

请使用Markdown格式输出文档。"""
    }
}

# 环境变量配置
def get_env_config():
    """获取环境变量配置"""
    return {
        "llm_source": os.getenv("CODE_ANALYZER_LLM_SOURCE", LLM_CONFIG["source"]),
        "llm_model": os.getenv("CODE_ANALYZER_LLM_MODEL", LLM_CONFIG["model"]),
        "web_host": os.getenv("CODE_ANALYZER_WEB_HOST", WEB_CONFIG["host"]),
        "web_port": int(os.getenv("CODE_ANALYZER_WEB_PORT", WEB_CONFIG["port"])),
        "debug": os.getenv("CODE_ANALYZER_DEBUG", "false").lower() == "true",
    }

# 获取完整配置
def get_config():
    """获取完整的应用配置"""
    env_config = get_env_config()
    
    # 合并环境变量配置
    config = {
        "app": {
            "name": APP_NAME,
            "version": APP_VERSION,
            "description": APP_DESCRIPTION,
            "root": PROJECT_ROOT,
        },
        "llm": {
            **LLM_CONFIG,
            "source": env_config["llm_source"],
            "model": env_config["llm_model"],
        },
        "web": {
            **WEB_CONFIG,
            "host": env_config["web_host"],
            "port": env_config["web_port"],
        },
        "cli": CLI_CONFIG,
        "output": OUTPUT_CONFIG,
        "security": SECURITY_CONFIG,
        "performance": PERFORMANCE_CONFIG,
        "cache": CACHE_CONFIG,
        "log": LOG_CONFIG,
        "analysis_types": ANALYSIS_TYPES,
        "supported_extensions": SUPPORTED_EXTENSIONS,
        "prompt_templates": PROMPT_TEMPLATES,
        "debug": env_config["debug"],
    }
    
    return config

# 验证配置
def validate_config(config):
    """验证配置的有效性"""
    errors = []
    
    # 检查必要的目录
    if not config["app"]["root"].exists():
        errors.append(f"项目根目录不存在: {config['app']['root']}")
    
    # 检查端口范围
    if not (1 <= config["web"]["port"] <= 65535):
        errors.append(f"Web端口超出有效范围: {config['web']['port']}")
    
    # 检查文件大小限制
    if config["security"]["max_file_size"] <= 0:
        errors.append("文件大小限制必须大于0")
    
    return errors

# 初始化配置
def init_config():
    """初始化配置，创建必要的目录"""
    config = get_config()
    
    # 创建输出目录
    output_dir = PROJECT_ROOT / config["output"]["results_dir"]
    output_dir.mkdir(exist_ok=True)
    
    # 创建缓存目录
    if config["cache"]["enabled"]:
        cache_dir = PROJECT_ROOT / config["cache"]["dir"]
        cache_dir.mkdir(exist_ok=True)
    
    # 验证配置
    errors = validate_config(config)
    if errors:
        raise ValueError(f"配置验证失败: {'; '.join(errors)}")
    
    return config

# 默认配置实例
DEFAULT_CONFIG = get_config()