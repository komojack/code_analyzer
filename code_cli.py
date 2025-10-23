#!/usr/bin/env python3
"""
代码解析助手 - 命令行界面
提供交互式的代码分析功能
"""

import os
import sys
import argparse
from pathlib import Path
from code_analyzer import CodeAnalyzer

class CodeAnalyzerCLI:
    """代码解析助手命令行界面"""
    
    def __init__(self):
        self.analyzer = CodeAnalyzer()
        self.current_file = None
        self.analysis_history = []
    
    def print_banner(self):
        """打印欢迎横幅"""
        print("="*60)
        print("🔍 代码解析助手 - Code Analyzer")
        print("="*60)
        print("基于 LazyLLM 的智能代码分析工具")
        print("支持多种编程语言的代码分析、安全检查、性能优化建议等")
        print("="*60)
    
    def print_help(self):
        """打印帮助信息"""
        help_text = """
可用命令:
  analyze <文件路径> [类型]     - 分析指定文件
  analyze-dir <目录路径> [类型] - 分析目录中的所有代码文件
  load <文件路径>              - 加载文件（不分析）
  info                        - 显示当前加载文件的信息
  history                     - 显示分析历史
  clear                       - 清空屏幕
  help                        - 显示此帮助信息
  exit/quit                   - 退出程序

分析类型:
  comprehensive (默认)         - 全面分析
  security                    - 安全分析
  performance                 - 性能分析
  documentation               - 文档生成

支持的文件类型:
  .py, .js, .ts, .java, .cpp, .c, .h, .hpp, .cs, .go, .rs, .php, .rb, .swift, .kt

示例:
  analyze example.py
  analyze example.py security
  analyze-dir ./src performance
        """
        print(help_text)
    
    def load_file(self, file_path: str):
        """加载文件"""
        if not os.path.exists(file_path):
            print(f"❌ 错误：文件不存在 - {file_path}")
            return False
        
        file_ext = Path(file_path).suffix.lower()
        if file_ext not in self.analyzer.supported_extensions:
            print(f"❌ 错误：不支持的文件类型 - {file_ext}")
            return False
        
        self.current_file = os.path.abspath(file_path)
        file_info = self.analyzer.get_file_info(self.current_file)
        
        print(f"✅ 文件已加载: {self.current_file}")
        print(f"   📄 文件名: {file_info['name']}")
        print(f"   📏 大小: {file_info['size']} 字节")
        print(f"   📝 行数: {file_info['lines']} 行")
        return True
    
    def show_file_info(self):
        """显示当前文件信息"""
        if not self.current_file:
            print("❌ 没有加载任何文件")
            return
        
        file_info = self.analyzer.get_file_info(self.current_file)
        print(f"📁 当前文件: {self.current_file}")
        print(f"📄 文件名: {file_info['name']}")
        print(f"🔧 类型: {file_info['extension']}")
        print(f"📏 大小: {file_info['size']} 字节")
        print(f"📝 行数: {file_info['lines']} 行")
        
        # 如果是Python文件，显示AST分析
        if file_info['extension'] == '.py':
            code = self.analyzer.read_code_file(self.current_file)
            ast_analysis = self.analyzer.analyze_python_ast(code)
            if 'error' not in ast_analysis:
                print(f"🏗️  类: {len(ast_analysis['classes'])} 个")
                print(f"⚙️  函数: {len(ast_analysis['functions'])} 个")
                print(f"📦 导入: {len(ast_analysis['imports'])} 个")
    
    def analyze_file(self, file_path: str, analysis_type: str = "comprehensive"):
        """分析文件"""
        print(f"🔍 开始分析文件: {file_path}")
        print(f"📊 分析类型: {analysis_type}")
        print("⏳ 正在分析，请稍候...")
        
        result = self.analyzer.analyze_code(file_path, analysis_type)
        
        if result.startswith("错误") or result.startswith("分析失败"):
            print(f"❌ {result}")
            return
        
        print("\n" + "="*60)
        print("📋 分析结果:")
        print("="*60)
        print(result)
        
        # 保存到历史记录
        self.analysis_history.append({
            'file': file_path,
            'type': analysis_type,
            'timestamp': self.get_timestamp()
        })
        
        # 询问是否保存结果
        save = input("\n💾 是否保存分析结果到文件? (y/n): ").lower().strip()
        if save in ['y', 'yes', '是']:
            output_dir = "analysis_results"
            output_file = self.analyzer.save_analysis_result(result, output_dir, file_path, analysis_type)
            print(f"✅ 分析结果已保存到: {output_file}")
    
    def analyze_directory(self, dir_path: str, analysis_type: str = "comprehensive"):
        """分析目录"""
        if not os.path.isdir(dir_path):
            print(f"❌ 错误：目录不存在 - {dir_path}")
            return
        
        print(f"🔍 开始分析目录: {dir_path}")
        print(f"📊 分析类型: {analysis_type}")
        print("⏳ 正在扫描文件...")
        
        # 先扫描文件
        code_files = []
        for root, dirs, files in os.walk(dir_path):
            for file in files:
                file_path = os.path.join(root, file)
                file_ext = Path(file_path).suffix.lower()
                if file_ext in self.analyzer.supported_extensions:
                    code_files.append(file_path)
        
        if not code_files:
            print("❌ 目录中没有找到支持的代码文件")
            return
        
        print(f"📁 找到 {len(code_files)} 个代码文件")
        
        # 询问是否继续
        confirm = input("🤔 是否继续分析所有文件? (y/n): ").lower().strip()
        if confirm not in ['y', 'yes', '是']:
            print("❌ 分析已取消")
            return
        
        results = self.analyzer.analyze_directory(dir_path, analysis_type)
        
        print("\n" + "="*60)
        print("📋 目录分析完成")
        print("="*60)
        
        # 保存结果
        output_dir = "analysis_results"
        os.makedirs(output_dir, exist_ok=True)
        
        success_count = 0
        for file_path, result in results.items():
            if not result.startswith("错误") and not result.startswith("分析失败"):
                output_file = self.analyzer.save_analysis_result(result, output_dir, file_path, analysis_type)
                print(f"✅ {file_path} -> {output_file}")
                success_count += 1
            else:
                print(f"❌ {file_path}: {result}")
        
        print(f"\n📊 分析完成: {success_count}/{len(results)} 个文件成功")
    
    def show_history(self):
        """显示分析历史"""
        if not self.analysis_history:
            print("📝 暂无分析历史")
            return
        
        print("📚 分析历史:")
        print("-" * 60)
        for i, record in enumerate(self.analysis_history, 1):
            print(f"{i:2d}. {record['timestamp']} - {record['type']}")
            print(f"    📁 {record['file']}")
    
    def get_timestamp(self):
        """获取时间戳"""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def run_interactive(self):
        """运行交互式界面"""
        self.print_banner()
        print("💡 输入 'help' 查看帮助信息")
        print("💡 输入 'exit' 或 'quit' 退出程序")
        print()
        
        while True:
            try:
                command = input("🔍 Code Analyzer> ").strip()
                
                if not command:
                    continue
                
                parts = command.split()
                cmd = parts[0].lower()
                
                if cmd in ['exit', 'quit']:
                    print("👋 再见！")
                    break
                
                elif cmd == 'help':
                    self.print_help()
                
                elif cmd == 'clear':
                    os.system('cls' if os.name == 'nt' else 'clear')
                    self.print_banner()
                
                elif cmd == 'info':
                    self.show_file_info()
                
                elif cmd == 'history':
                    self.show_history()
                
                elif cmd == 'load':
                    if len(parts) < 2:
                        print("❌ 用法: load <文件路径>")
                        continue
                    self.load_file(parts[1])
                
                elif cmd == 'analyze':
                    if len(parts) < 2:
                        print("❌ 用法: analyze <文件路径> [分析类型]")
                        continue
                    
                    file_path = parts[1]
                    analysis_type = parts[2] if len(parts) > 2 else "comprehensive"
                    
                    if analysis_type not in ['comprehensive', 'security', 'performance', 'documentation']:
                        print("❌ 无效的分析类型。支持: comprehensive, security, performance, documentation")
                        continue
                    
                    self.analyze_file(file_path, analysis_type)
                
                elif cmd == 'analyze-dir':
                    if len(parts) < 2:
                        print("❌ 用法: analyze-dir <目录路径> [分析类型]")
                        continue
                    
                    dir_path = parts[1]
                    analysis_type = parts[2] if len(parts) > 2 else "comprehensive"
                    
                    if analysis_type not in ['comprehensive', 'security', 'performance', 'documentation']:
                        print("❌ 无效的分析类型。支持: comprehensive, security, performance, documentation")
                        continue
                    
                    self.analyze_directory(dir_path, analysis_type)
                
                else:
                    print(f"❌ 未知命令: {cmd}")
                    print("💡 输入 'help' 查看帮助信息")
                
                print()  # 空行分隔
                
            except KeyboardInterrupt:
                print("\n👋 再见！")
                break
            except Exception as e:
                print(f"❌ 发生错误: {str(e)}")

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="代码解析助手 - 基于LazyLLM的智能代码分析工具")
    parser.add_argument('file', nargs='?', help='要分析的文件路径')
    parser.add_argument('--type', '-t', choices=['comprehensive', 'security', 'performance', 'documentation'], 
                       default='comprehensive', help='分析类型')
    parser.add_argument('--directory', '-d', action='store_true', help='分析目录模式')
    parser.add_argument('--interactive', '-i', action='store_true', help='启动交互式界面')
    
    args = parser.parse_args()
    
    cli = CodeAnalyzerCLI()
    
    # 如果没有参数或指定了交互模式，启动交互式界面
    if not args.file or args.interactive:
        cli.run_interactive()
        return
    
    # 命令行模式
    if args.directory:
        cli.analyze_directory(args.file, args.type)
    else:
        cli.analyze_file(args.file, args.type)

if __name__ == "__main__":
    main()