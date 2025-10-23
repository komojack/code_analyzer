import os
import sys
import ast
import json
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime
import lazyllm

class CodeAnalyzer:
    """代码解析助手核心类"""
    
    def __init__(self):
        self.llm = self._get_llm()
        self.supported_extensions = {'.py', '.js', '.ts', '.java', '.cpp', '.c', '.h', '.hpp', '.cs', '.go', '.rs', '.php', '.rb', '.swift', '.kt'}
        
    def _get_llm(self):
        """获取LLM实例"""
        return lazyllm.OnlineChatModule(source="sensenova", model="DeepSeek-V3-1")
    
    def read_code_file(self, file_path: str) -> str:
        """读取代码文件内容"""
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        except Exception as e:
            return f"读取文件失败: {str(e)}"
    
    def get_file_info(self, file_path: str) -> Dict[str, Any]:
        """获取文件基本信息"""
        path = Path(file_path)
        return {
            'name': path.name,
            'extension': path.suffix,
            'size': path.stat().st_size if path.exists() else 0,
            'lines': len(self.read_code_file(file_path).splitlines()) if path.exists() else 0
        }
    
    def analyze_python_ast(self, code: str) -> Dict[str, Any]:
        """分析Python代码的AST结构"""
        try:
            tree = ast.parse(code)
            analysis = {
                'classes': [],
                'functions': [],
                'imports': [],
                'variables': []
            }
            
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    analysis['classes'].append({
                        'name': node.name,
                        'line': node.lineno,
                        'methods': [n.name for n in node.body if isinstance(n, ast.FunctionDef)]
                    })
                elif isinstance(node, ast.FunctionDef):
                    analysis['functions'].append({
                        'name': node.name,
                        'line': node.lineno,
                        'args': [arg.arg for arg in node.args.args]
                    })
                elif isinstance(node, ast.Import):
                    for alias in node.names:
                        analysis['imports'].append({
                            'name': alias.name,
                            'alias': alias.asname,
                            'line': node.lineno
                        })
                elif isinstance(node, ast.ImportFrom):
                    analysis['imports'].append({
                        'module': node.module,
                        'names': [alias.name for alias in node.names],
                        'line': node.lineno
                    })
                elif isinstance(node, ast.Assign):
                    for target in node.targets:
                        if isinstance(target, ast.Name):
                            analysis['variables'].append({
                                'name': target.id,
                                'line': node.lineno
                            })
            
            return analysis
        except Exception as e:
            return {'error': f"AST分析失败: {str(e)}"}
    
    def build_analysis_prompt(self, code: str, file_info: Dict[str, Any], analysis_type: str = "comprehensive") -> tuple[str, dict]:
        """构建代码分析提示词"""
        
        if analysis_type == "comprehensive":
            instruction = """你是一位资深的代码分析专家。请对提供的代码进行全面分析，包括：

1. **代码概述**：简要描述代码的主要功能和用途
2. **架构分析**：分析代码的整体架构和设计模式
3. **函数/类分析**：列出主要的函数和类，说明其功能
4. **依赖关系**：分析代码的依赖关系和导入模块
5. **代码质量**：评估代码质量，指出潜在问题
6. **优化建议**：提供代码优化和改进建议
7. **安全性分析**：识别潜在的安全风险

请用中文回答，结构清晰，重点突出。

文件信息：
- 文件名：{file_name}
- 文件类型：{file_extension}
- 文件大小：{file_size} 字节
- 代码行数：{file_lines} 行

代码内容：
{code_content}"""
        
        elif analysis_type == "security":
            instruction = """你是一位代码安全专家。请专门分析代码中的安全问题：

1. **安全漏洞**：识别常见的安全漏洞（如SQL注入、XSS、CSRF等）
2. **敏感信息**：检查是否有硬编码的密码、API密钥等敏感信息
3. **输入验证**：分析输入验证和数据清理是否充分
4. **权限控制**：检查访问控制和权限验证机制
5. **加密使用**：评估加密算法和实现的安全性
6. **安全建议**：提供具体的安全改进建议

文件信息：
- 文件名：{file_name}
- 文件类型：{file_extension}

代码内容：
{code_content}"""
        
        elif analysis_type == "performance":
            instruction = """你是一位性能优化专家。请专门分析代码的性能问题：

1. **性能瓶颈**：识别可能的性能瓶颈
2. **算法复杂度**：分析时间和空间复杂度
3. **资源使用**：评估内存、CPU等资源使用情况
4. **并发处理**：分析并发和异步处理的效率
5. **数据库操作**：检查数据库查询和操作的效率
6. **优化建议**：提供具体的性能优化建议

文件信息：
- 文件名：{file_name}
- 文件类型：{file_extension}

代码内容：
{code_content}"""
        
        elif analysis_type == "documentation":
            instruction = """你是一位技术文档专家。请为代码生成详细的文档：

1. **API文档**：为函数和类生成API文档
2. **使用说明**：编写代码的使用方法和示例
3. **参数说明**：详细说明函数参数和返回值
4. **注释建议**：建议添加的代码注释
5. **README内容**：生成项目README的相关内容

请使用Markdown格式输出文档。

文件信息：
- 文件名：{file_name}
- 文件类型：{file_extension}

代码内容：
{code_content}"""
        
        else:
            raise ValueError(f"不支持的分析类型: {analysis_type}")
        
        extra_keys = {
            "file_name": str(file_info['name']),
            "file_extension": str(file_info['extension']),
            "file_size": str(file_info['size']),
            "file_lines": str(file_info['lines']),
            "code_content": str(code)
        }
        
        return instruction, extra_keys
    
    def analyze_code(self, file_path: str, analysis_type: str = "comprehensive") -> str:
        """分析代码文件"""
        # 检查文件是否存在
        if not os.path.exists(file_path):
            return f"错误：文件不存在 - {file_path}"
        
        # 检查文件扩展名
        file_ext = Path(file_path).suffix.lower()
        if file_ext not in self.supported_extensions:
            return f"错误：不支持的文件类型 - {file_ext}"
        
        # 读取文件内容
        code_content = self.read_code_file(file_path)
        if code_content.startswith("读取文件失败"):
            return code_content
        
        # 获取文件信息
        file_info = self.get_file_info(file_path)
        
        # 构建提示词
        instruction, extra_keys = self.build_analysis_prompt(code_content, file_info, analysis_type)
        
        # 配置LLM
        self.llm.prompt(lazyllm.ChatPrompter(instruction=instruction, extra_keys=list(extra_keys.keys())))
        
        # 执行分析
        try:
            result = self.llm(extra_keys)
            return result
        except Exception as e:
            return f"分析失败: {str(e)}"
    
    def analyze_directory(self, dir_path: str, analysis_type: str = "comprehensive") -> Dict[str, str]:
        """分析目录中的所有代码文件"""
        if not os.path.isdir(dir_path):
            return {"error": f"错误：目录不存在 - {dir_path}"}
        
        results = {}
        for root, dirs, files in os.walk(dir_path):
            for file in files:
                file_path = os.path.join(root, file)
                file_ext = Path(file_path).suffix.lower()
                
                if file_ext in self.supported_extensions:
                    relative_path = os.path.relpath(file_path, dir_path)
                    print(f"正在分析: {relative_path}")
                    results[relative_path] = self.analyze_code(file_path, analysis_type)
        
        return results
    
    def save_analysis_result(self, result: str, output_path: str, file_path: str, analysis_type: str):
        """保存分析结果到文件"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_name = Path(file_path).stem
        
        output_file = f"{file_name}_{analysis_type}_analysis_{timestamp}.md"
        full_output_path = os.path.join(output_path, output_file)
        
        # 确保输出目录存在
        os.makedirs(output_path, exist_ok=True)
        
        with open(full_output_path, 'w', encoding='utf-8') as f:
            f.write(f"# 代码分析报告\n\n")
            f.write(f"**文件路径**: {file_path}\n")
            f.write(f"**分析类型**: {analysis_type}\n")
            f.write(f"**分析时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write("---\n\n")
            f.write(result)
        
        return full_output_path

def main():
    """命令行入口函数"""
    if len(sys.argv) < 2:
        print("使用方法:")
        print("  python code_analyzer.py <文件路径> [分析类型]")
        print("  python code_analyzer.py <目录路径> [分析类型] --directory")
        print("")
        print("分析类型:")
        print("  comprehensive - 全面分析（默认）")
        print("  security - 安全分析")
        print("  performance - 性能分析")
        print("  documentation - 文档生成")
        sys.exit(1)
    
    path = sys.argv[1]
    analysis_type = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else "comprehensive"
    is_directory = "--directory" in sys.argv
    
    analyzer = CodeAnalyzer()
    
    if is_directory:
        print(f"开始分析目录: {path}")
        results = analyzer.analyze_directory(path, analysis_type)
        
        # 保存结果
        output_dir = "analysis_results"
        os.makedirs(output_dir, exist_ok=True)
        
        for file_path, result in results.items():
            if not result.startswith("错误") and not result.startswith("分析失败"):
                output_file = analyzer.save_analysis_result(result, output_dir, file_path, analysis_type)
                print(f"分析结果已保存: {output_file}")
    else:
        print(f"开始分析文件: {path}")
        result = analyzer.analyze_code(path, analysis_type)
        print("\n" + "="*50)
        print("分析结果:")
        print("="*50)
        print(result)
        
        # 保存结果
        output_dir = "analysis_results"
        output_file = analyzer.save_analysis_result(result, output_dir, path, analysis_type)
        print(f"\n分析结果已保存到: {output_file}")

if __name__ == "__main__":
    main()