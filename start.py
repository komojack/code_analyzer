#!/usr/bin/env python3
"""
代码解析助手 - 启动脚本
提供统一的启动入口
"""

import sys
import argparse
from pathlib import Path

def main():
    """主启动函数"""
    parser = argparse.ArgumentParser(
        description="代码解析助手 - 基于LazyLLM的智能代码分析工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  python start.py --web                    # 启动Web界面
  python start.py --cli                    # 启动交互式CLI
  python start.py file.py                  # 直接分析文件
  python start.py file.py --type security  # 指定分析类型
  python start.py ./src --directory        # 分析目录
        """
    )
    
    # 模式选择
    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument('--web', action='store_true', help='启动Web界面')
    mode_group.add_argument('--cli', action='store_true', help='启动交互式CLI')
    
    # 文件/目录分析
    parser.add_argument('path', nargs='?', help='要分析的文件或目录路径')
    parser.add_argument('--directory', '-d', action='store_true', help='分析目录模式')
    parser.add_argument('--type', '-t', 
                       choices=['comprehensive', 'security', 'performance', 'documentation'],
                       default='comprehensive', help='分析类型')
    
    # Web界面选项
    parser.add_argument('--host', default='127.0.0.1', help='Web服务器地址')
    parser.add_argument('--port', type=int, default=7860, help='Web服务器端口')
    parser.add_argument('--share', action='store_true', help='创建公共链接')
    
    args = parser.parse_args()
    
    # 打印欢迎信息
    print("="*60)
    print("🔍 代码解析助手 - Code Analyzer")
    print("="*60)
    print("基于 LazyLLM 的智能代码分析工具")
    print("="*60)
    
    try:
        if args.web:
            # 启动Web界面
            print("🚀 启动Web界面...")
            from code_web import CodeAnalyzerWeb
            
            web_app = CodeAnalyzerWeb()
            interface = web_app.create_interface()
            
            print(f"🌐 访问地址: http://{args.host}:{args.port}")
            interface.launch(
                server_name=args.host,
                server_port=args.port,
                share=args.share,
                show_error=True
            )
            
        elif args.cli:
            # 启动交互式CLI
            print("🖥️  启动交互式CLI...")
            from code_cli import CodeAnalyzerCLI
            
            cli = CodeAnalyzerCLI()
            cli.run_interactive()
            
        elif args.path:
            # 直接分析模式
            from code_analyzer import CodeAnalyzer
            
            analyzer = CodeAnalyzer()
            
            if args.directory:
                print(f"📁 分析目录: {args.path}")
                results = analyzer.analyze_directory(args.path, args.type)
                
                # 保存结果
                import os
                output_dir = "analysis_results"
                os.makedirs(output_dir, exist_ok=True)
                
                success_count = 0
                for file_path, result in results.items():
                    if not result.startswith("错误") and not result.startswith("分析失败"):
                        output_file = analyzer.save_analysis_result(result, output_dir, file_path, args.type)
                        print(f"✅ {file_path} -> {output_file}")
                        success_count += 1
                    else:
                        print(f"❌ {file_path}: {result}")
                
                print(f"\n📊 分析完成: {success_count}/{len(results)} 个文件成功")
                
            else:
                print(f"📄 分析文件: {args.path}")
                result = analyzer.analyze_code(args.path, args.type)
                
                if result.startswith("错误") or result.startswith("分析失败"):
                    print(f"❌ {result}")
                    sys.exit(1)
                
                print("\n" + "="*60)
                print("📋 分析结果:")
                print("="*60)
                print(result)
                
                # 保存结果
                output_dir = "analysis_results"
                output_file = analyzer.save_analysis_result(result, output_dir, args.path, args.type)
                print(f"\n💾 分析结果已保存到: {output_file}")
        
        else:
            # 显示帮助信息
            parser.print_help()
            print("\n💡 提示:")
            print("  - 使用 --web 启动Web界面")
            print("  - 使用 --cli 启动交互式命令行")
            print("  - 直接指定文件路径进行快速分析")
            
    except KeyboardInterrupt:
        print("\n👋 程序已退出")
    except ImportError as e:
        print(f"❌ 导入错误: {e}")
        print("💡 请确保已安装所有依赖: pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 发生错误: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()