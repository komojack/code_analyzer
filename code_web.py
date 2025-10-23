#!/usr/bin/env python3
"""
代码解析助手 - Web界面
基于Gradio的Web用户界面
"""

import os
import sys
import gradio as gr
import tempfile
from pathlib import Path
from datetime import datetime
from code_analyzer import CodeAnalyzer

class CodeAnalyzerWeb:
    """代码解析助手Web界面"""
    
    def __init__(self):
        self.analyzer = CodeAnalyzer()
        self.analysis_history = []
    
    def analyze_uploaded_file(self, file, analysis_type):
        """分析上传的文件"""
        if file is None:
            return "❌ 请先上传文件", ""
        
        try:
            # 检查文件类型
            file_ext = Path(file.name).suffix.lower()
            if file_ext not in self.analyzer.supported_extensions:
                return f"❌ 不支持的文件类型: {file_ext}", ""
            
            # 分析文件
            result = self.analyzer.analyze_code(file.name, analysis_type)
            
            if result.startswith("错误") or result.startswith("分析失败"):
                return f"❌ {result}", ""
            
            # 记录历史
            self.analysis_history.append({
                'file': Path(file.name).name,
                'type': analysis_type,
                'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'result': result[:200] + "..." if len(result) > 200 else result
            })
            
            return "✅ 分析完成", result
            
        except Exception as e:
            return f"❌ 分析失败: {str(e)}", ""
    
    def analyze_code_text(self, code_text, file_extension, analysis_type):
        """分析输入的代码文本"""
        if not code_text.strip():
            return "❌ 请输入代码内容", ""
        
        if not file_extension:
            return "❌ 请选择文件类型", ""
        
        try:
            # 创建临时文件
            with tempfile.NamedTemporaryFile(mode='w', suffix=file_extension, delete=False, encoding='utf-8') as temp_file:
                temp_file.write(code_text)
                temp_file_path = temp_file.name
            
            # 分析代码
            result = self.analyzer.analyze_code(temp_file_path, analysis_type)
            
            # 清理临时文件
            os.unlink(temp_file_path)
            
            if result.startswith("错误") or result.startswith("分析失败"):
                return f"❌ {result}", ""
            
            # 记录历史
            self.analysis_history.append({
                'file': f"代码片段{file_extension}",
                'type': analysis_type,
                'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'result': result[:200] + "..." if len(result) > 200 else result
            })
            
            return "✅ 分析完成", result
            
        except Exception as e:
            return f"❌ 分析失败: {str(e)}", ""
    
    def get_analysis_history(self):
        """获取分析历史"""
        if not self.analysis_history:
            return "暂无分析历史"
        
        history_text = "# 分析历史\n\n"
        for i, record in enumerate(reversed(self.analysis_history[-10:]), 1):  # 显示最近10条
            history_text += f"## {i}. {record['timestamp']}\n"
            history_text += f"**文件**: {record['file']}\n"
            history_text += f"**类型**: {record['type']}\n"
            history_text += f"**结果预览**: {record['result']}\n\n"
            history_text += "---\n\n"
        
        return history_text
    
    def save_result_to_file(self, result, filename_prefix="analysis"):
        """保存结果到文件"""
        if not result.strip():
            return "❌ 没有结果可保存"
        
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{filename_prefix}_{timestamp}.md"
            
            # 确保输出目录存在
            output_dir = "analysis_results"
            os.makedirs(output_dir, exist_ok=True)
            
            filepath = os.path.join(output_dir, filename)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f"# 代码分析报告\n\n")
                f.write(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                f.write("---\n\n")
                f.write(result)
            
            return f"✅ 结果已保存到: {filepath}"
            
        except Exception as e:
            return f"❌ 保存失败: {str(e)}"
    
    def create_interface(self):
        """创建Gradio界面"""
        
        # 自定义CSS样式
        css = """
        .gradio-container {
            font-family: 'Microsoft YaHei', sans-serif;
        }
        .main-header {
            text-align: center;
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 10px;
            margin-bottom: 20px;
        }
        .analysis-result {
            background-color: #f8f9fa;
            border: 1px solid #dee2e6;
            border-radius: 5px;
            padding: 15px;
            margin-top: 10px;
        }
        """
        
        with gr.Blocks(css=css, title="代码解析助手") as interface:
            
            # 标题
            gr.HTML("""
            <div class="main-header">
                <h1>🔍 代码解析助手</h1>
                <p>基于 LazyLLM 的智能代码分析工具</p>
                <p>支持多种编程语言的代码分析、安全检查、性能优化建议等</p>
            </div>
            """)
            
            with gr.Tabs():
                
                # 文件上传分析标签页
                with gr.TabItem("📁 文件上传分析"):
                    with gr.Row():
                        with gr.Column(scale=1):
                            file_input = gr.File(
                                label="上传代码文件",
                                file_types=[".py", ".js", ".ts", ".java", ".cpp", ".c", ".h", ".hpp", ".cs", ".go", ".rs", ".php", ".rb", ".swift", ".kt"]
                            )
                            
                            analysis_type_file = gr.Dropdown(
                                choices=["comprehensive", "security", "performance", "documentation"],
                                value="comprehensive",
                                label="分析类型",
                                info="选择分析的重点方向"
                            )
                            
                            analyze_file_btn = gr.Button("🔍 开始分析", variant="primary")
                        
                        with gr.Column(scale=2):
                            file_status = gr.Textbox(label="状态", interactive=False)
                            file_result = gr.Textbox(
                                label="分析结果",
                                lines=20,
                                max_lines=30,
                                interactive=False
                            )
                            
                            save_file_btn = gr.Button("💾 保存结果")
                            save_file_status = gr.Textbox(label="保存状态", interactive=False)
                
                # 代码文本分析标签页
                with gr.TabItem("📝 代码文本分析"):
                    with gr.Row():
                        with gr.Column(scale=1):
                            code_input = gr.Textbox(
                                label="输入代码",
                                lines=15,
                                max_lines=25,
                                placeholder="在此粘贴您的代码..."
                            )
                            
                            file_ext_input = gr.Dropdown(
                                choices=[".py", ".js", ".ts", ".java", ".cpp", ".c", ".h", ".hpp", ".cs", ".go", ".rs", ".php", ".rb", ".swift", ".kt"],
                                value=".py",
                                label="文件类型",
                                info="选择代码的编程语言"
                            )
                            
                            analysis_type_text = gr.Dropdown(
                                choices=["comprehensive", "security", "performance", "documentation"],
                                value="comprehensive",
                                label="分析类型"
                            )
                            
                            analyze_text_btn = gr.Button("🔍 开始分析", variant="primary")
                        
                        with gr.Column(scale=2):
                            text_status = gr.Textbox(label="状态", interactive=False)
                            text_result = gr.Textbox(
                                label="分析结果",
                                lines=20,
                                max_lines=30,
                                interactive=False
                            )
                            
                            save_text_btn = gr.Button("💾 保存结果")
                            save_text_status = gr.Textbox(label="保存状态", interactive=False)
                
                # 分析历史标签页
                with gr.TabItem("📚 分析历史"):
                    with gr.Column():
                        refresh_history_btn = gr.Button("🔄 刷新历史", variant="secondary")
                        history_display = gr.Markdown(
                            value="暂无分析历史",
                            label="历史记录"
                        )
                
                # 帮助信息标签页
                with gr.TabItem("❓ 帮助信息"):
                    gr.Markdown("""
                    ## 🔍 代码解析助手使用指南
                    
                    ### 功能特性
                    - **全面分析**: 代码概述、架构分析、函数/类分析、依赖关系、代码质量评估
                    - **安全分析**: 安全漏洞检测、敏感信息扫描、输入验证检查
                    - **性能分析**: 性能瓶颈识别、算法复杂度分析、优化建议
                    - **文档生成**: API文档、使用说明、参数说明、注释建议
                    
                    ### 支持的编程语言
                    - **Python** (.py)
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
                    
                    ### 使用方法
                    1. **文件上传**: 上传代码文件进行分析
                    2. **代码输入**: 直接粘贴代码片段进行分析
                    3. **选择分析类型**: 根据需求选择不同的分析重点
                    4. **查看结果**: 获得详细的分析报告
                    5. **保存结果**: 将分析结果保存为Markdown文件
                    
                    ### 分析类型说明
                    - **comprehensive**: 全面分析，包含代码概述、架构、质量评估等
                    - **security**: 专注于安全问题检测和建议
                    - **performance**: 专注于性能优化和效率提升
                    - **documentation**: 生成详细的技术文档
                    
                    ### 注意事项
                    - 文件大小建议不超过1MB
                    - 分析时间取决于代码复杂度，请耐心等待
                    - 结果会自动保存到 `analysis_results` 目录
                    """)
            
            # 事件绑定
            analyze_file_btn.click(
                fn=self.analyze_uploaded_file,
                inputs=[file_input, analysis_type_file],
                outputs=[file_status, file_result]
            )
            
            analyze_text_btn.click(
                fn=self.analyze_code_text,
                inputs=[code_input, file_ext_input, analysis_type_text],
                outputs=[text_status, text_result]
            )
            
            save_file_btn.click(
                fn=lambda result: self.save_result_to_file(result, "file_analysis"),
                inputs=[file_result],
                outputs=[save_file_status]
            )
            
            save_text_btn.click(
                fn=lambda result: self.save_result_to_file(result, "text_analysis"),
                inputs=[text_result],
                outputs=[save_text_status]
            )
            
            refresh_history_btn.click(
                fn=self.get_analysis_history,
                outputs=[history_display]
            )
        
        return interface

def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description="代码解析助手 Web界面")
    parser.add_argument('--host', default='127.0.0.1', help='服务器地址')
    parser.add_argument('--port', type=int, default=7860, help='服务器端口')
    parser.add_argument('--share', action='store_true', help='创建公共链接')
    
    args = parser.parse_args()
    
    # 创建Web应用
    web_app = CodeAnalyzerWeb()
    interface = web_app.create_interface()
    
    print("🚀 启动代码解析助手 Web界面...")
    print(f"🌐 访问地址: http://{args.host}:{args.port}")
    
    # 启动服务器
    interface.launch(
        server_name=args.host,
        server_port=args.port,
        share=args.share,
        show_error=True
    )

if __name__ == "__main__":
    main()