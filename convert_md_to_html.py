import markdown
from pygments.formatters import HtmlFormatter
import os
import sys

def convert_markdown_to_html(input_file="note.md", output_file="index.html"):
    """
    將 Markdown 檔案轉換為美化的 HTML 檔案
    """
    
    # 檢查輸入檔案是否存在
    if not os.path.exists(input_file):
        print(f"❌ 錯誤：找不到檔案 '{input_file}'")
        return False
    
    try:
        # 讀取 Markdown 檔案
        with open(input_file, "r", encoding="utf-8") as f:
            md_content = f.read()
        
        # 使用更多擴充功能處理 Markdown
        html_body = markdown.markdown(
            md_content,
            extensions=[
                "fenced_code",      # 程式碼區塊
                "codehilite",       # 語法高亮
                "tables",           # 表格支援
                "toc",              # 目錄生成
                "extra",            # 額外功能（包含許多實用擴充）
                "nl2br",            # 換行轉 <br>
            ],
            extension_configs={
                'codehilite': {
                    'use_pygments': True,
                    'css_class': 'codehilite',
                    'linenums': False,  # 可改為 True 來顯示行號
                }
            }
        )
        
        # 使用 native 主題產生 Pygments CSS
        pygments_css = HtmlFormatter(style="native").get_style_defs('.codehilite')
        
        # 改進的 CSS 樣式表（含複製按鈕和 toast）
        css_style = f"""
<style>
/* 網頁整體樣式 */
body {{
    font-family: 'Segoe UI', 'Noto Sans TC', 'Microsoft YaHei', sans-serif;
    margin: 0;
    padding: 40px;
    background-color: #fafafa;
    color: #2c3e50;
    line-height: 1.8;
    font-size: 16px;
    max-width: 1000px;
    margin-left: auto;
    margin-right: auto;
    box-sizing: border-box;
}}

/* 響應式設計 */
@media (max-width: 768px) {{
    body {{
        padding: 20px;
        font-size: 14px;
    }}
}}

/* 標題樣式 */
h1, h2, h3, h4, h5, h6 {{
    color: #1a1a1a;
    margin-top: 2em;
    margin-bottom: 1em;
    font-weight: 600;
}}

h1 {{
    border-bottom: 3px solid #3498db;
    padding-bottom: 10px;
    font-size: 2.2em;
}}

h2 {{
    border-bottom: 2px solid #e0e0e0;
    padding-bottom: 8px;
    font-size: 1.8em;
}}

h3 {{
    color: #34495e;
    font-size: 1.4em;
}}

/* 段落樣式 */
p {{
    margin-bottom: 1.2em;
    text-align: justify;
}}

/* 區塊引用樣式 */
blockquote {{
    border-left: 4px solid #3498db;
    padding: 12px 20px;
    margin: 1.5em 0;
    background-color: #f8f9fa;
    color: #555;
    border-radius: 0 4px 4px 0;
    font-style: italic;
}}

/* 清單樣式 */
ul, ol {{
    margin: 1em 0;
    padding-left: 2em;
}}

li {{
    margin-bottom: 0.5em;
}}

/* 表格樣式 */
table {{
    border-collapse: collapse;
    width: 100%;
    margin: 1.5em 0;
    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}}

th, td {{
    border: 1px solid #ddd;
    padding: 12px;
    text-align: left;
}}

th {{
    background-color: #3498db;
    color: white;
    font-weight: 600;
}}

tr:nth-child(even) {{
    background-color: #f2f2f2;
}}

tr:hover {{
    background-color: #e8f4f8;
}}

/* 單行程式碼 */
code {{
    background-color: #f1f2f6;
    padding: 3px 6px;
    border-radius: 4px;
    font-family: 'Fira Code', 'JetBrains Mono', 'Consolas', monospace;
    font-size: 0.9em;
    color: #e74c3c;
    border: 1px solid #e0e0e0;
    cursor: pointer;
    transition: background-color 0.2s ease;
}}

code:hover {{
    background-color: #e8f4f8;
}}

/* 多行程式碼區塊容器 */
.code-container {{
    position: relative;
    margin: 1.5em 0;
}}

/* 多行程式碼區塊 */
pre {{
    margin: 0;
    overflow-x: auto;
}}

.codehilite {{
    background-color: #282828;
    color: #f8f8f2;
    border-radius: 8px;
    padding: 20px;
    padding-top: 45px; /* 為複製按鈕留空間 */
    overflow-x: auto;
    font-family: 'Fira Code', 'JetBrains Mono', 'Consolas', monospace;
    font-size: 14px;
    line-height: 1.6;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
    border: 1px solid #404040;
    position: relative;
}}

/* 確保程式碼內的 code 標籤不會重複樣式 */
.codehilite code {{
    background-color: transparent;
    padding: 0;
    border: none;
    color: inherit;
    font-size: inherit;
    cursor: inherit;
}}

.codehilite .hll {{
    background-color: transparent !important;
}}

/* 複製按鈕樣式 */
.copy-btn {{
    position: absolute;
    top: 10px;
    right: 10px;
    background-color: #555;
    color: white;
    border: none;
    padding: 6px 12px;
    border-radius: 4px;
    cursor: pointer;
    font-size: 12px;
    transition: all 0.2s ease;
    font-family: 'Segoe UI', sans-serif;
    z-index: 10;
}}

.copy-btn:hover {{
    background-color: #3498db;
    transform: translateY(-1px);
}}

.copy-btn:active {{
    transform: translateY(0);
}}

.copy-btn.copied {{
    background-color: #27ae60;
}}

/* Toast 提示樣式 */
.toast {{
    position: fixed;
    top: 50px;
    left: 50%;
    transform: translateX(-50%);
    background-color: #27ae60;
    color: white;
    padding: 12px 24px;
    border-radius: 6px;
    font-size: 14px;
    font-weight: 500;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
    z-index: 1000;
    opacity: 0;
    transition: opacity 0.3s ease;
    pointer-events: none;
}}

.toast.show {{
    opacity: 1;
}}

/* 連結樣式 */
a {{
    color: #3498db;
    text-decoration: none;
    transition: color 0.3s ease;
}}

a:hover {{
    color: #2980b9;
    text-decoration: underline;
}}

/* 水平分隔線 */
hr {{
    border: none;
    height: 2px;
    background: linear-gradient(to right, #3498db, #e74c3c);
    margin: 2em 0;
}}

/* 目錄樣式 */
.toc {{
    background-color: #f8f9fa;
    border: 1px solid #e0e0e0;
    border-radius: 6px;
    padding: 20px;
    margin: 2em 0;
}}

.toc ul {{
    list-style-type: none;
    padding-left: 0;
}}

.toc li {{
    margin: 0.3em 0;
}}

.toc a {{
    color: #34495e;
    text-decoration: none;
}}

.toc a:hover {{
    color: #3498db;
}}

/* 語法高亮（native 主題） */
{pygments_css}
</style>"""
        
        # JavaScript 功能
        js_script = """
<script>
// Toast 提示功能
function showToast(message, duration = 2000) {
    // 移除現有的 toast
    const existingToast = document.querySelector('.toast');
    if (existingToast) {
        existingToast.remove();
    }
    
    // 創建新的 toast
    const toast = document.createElement('div');
    toast.className = 'toast';
    toast.textContent = message;
    document.body.appendChild(toast);
    
    // 顯示 toast
    setTimeout(() => {
        toast.classList.add('show');
    }, 100);
    
    // 隱藏並移除 toast
    setTimeout(() => {
        toast.classList.remove('show');
        setTimeout(() => {
            if (document.body.contains(toast)) {
                document.body.removeChild(toast);
            }
        }, 300);
    }, duration);
}

// 複製到剪貼簿功能
async function copyToClipboard(text) {
    try {
        await navigator.clipboard.writeText(text);
        return true;
    } catch (err) {
        // 降級方案
        const textArea = document.createElement('textarea');
        textArea.value = text;
        textArea.style.position = 'fixed';
        textArea.style.opacity = '0';
        document.body.appendChild(textArea);
        textArea.select();
        const successful = document.execCommand('copy');
        document.body.removeChild(textArea);
        return successful;
    }
}

// 當頁面載入完成後執行
document.addEventListener('DOMContentLoaded', function() {
    // 為多行程式碼區塊添加複製按鈕
    const codeBlocks = document.querySelectorAll('.codehilite');
    codeBlocks.forEach(block => {
        // 創建容器
        const container = document.createElement('div');
        container.className = 'code-container';
        
        // 將原始區塊包裝在容器中
        block.parentNode.insertBefore(container, block);
        container.appendChild(block);
        
        // 創建複製按鈕
        const copyBtn = document.createElement('button');
        copyBtn.className = 'copy-btn';
        copyBtn.textContent = '複製';
        copyBtn.setAttribute('aria-label', '複製程式碼');
        
        // 添加複製功能
        copyBtn.addEventListener('click', async function() {
            // 取得程式碼內容，排除複製按鈕的文字
            const codeElement = block.querySelector('code') || block;
            const codeText = codeElement.textContent || codeElement.innerText;
            const success = await copyToClipboard(codeText);
            
            if (success) {
                copyBtn.textContent = '已複製！';
                copyBtn.classList.add('copied');
                showToast('程式碼已複製到剪貼簿');
                
                setTimeout(() => {
                    copyBtn.textContent = '複製';
                    copyBtn.classList.remove('copied');
                }, 2000);
            } else {
                showToast('複製失敗，請手動選取複製', 3000);
            }
        });
        
        container.appendChild(copyBtn);
    });
    
    // 為單行程式碼添加點擊複製功能
    const inlineCodes = document.querySelectorAll('p code, li code, td code, th code');
    inlineCodes.forEach(code => {
        // 避免處理多行程式碼區塊內的 code
        if (code.closest('.codehilite')) {
            return;
        }
        
        code.addEventListener('click', async function() {
            const codeText = code.textContent || code.innerText;
            const success = await copyToClipboard(codeText);
            
            if (success) {
                showToast('程式碼已複製到剪貼簿');
                
                // 視覺回饋
                const originalBg = code.style.backgroundColor;
                code.style.backgroundColor = '#27ae60';
                code.style.color = 'white';
                
                setTimeout(() => {
                    code.style.backgroundColor = originalBg;
                    code.style.color = '';
                }, 200);
            } else {
                showToast('複製失敗，請手動選取複製', 3000);
            }
        });
        
        // 添加提示
        code.setAttribute('title', '點擊複製');
    });
});
</script>"""
        
        # 組合完整的 HTML 結構
        full_html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Markdown 預覽</title>
    {css_style}
</head>
<body>
{html_body}
{js_script}
</body>
</html>"""
        
        # 寫入 HTML 檔案
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(full_html)
        
        print(f"✅ 已成功生成美化版 HTML：{output_file}")
        return True
        
    except FileNotFoundError:
        print(f"❌ 錯誤：找不到檔案 '{input_file}'")
        return False
    except UnicodeDecodeError:
        print(f"❌ 錯誤：檔案 '{input_file}' 編碼格式不正確，請確保是 UTF-8 編碼")
        return False
    except Exception as e:
        print(f"❌ 發生未預期的錯誤：{str(e)}")
        return False

if __name__ == "__main__":
    # 可以透過命令列參數指定檔案名稱
    if len(sys.argv) >= 2:
        input_file = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) >= 3 else "index.html"
    else:
        input_file = "note.md"
        output_file = "index.html"
    
    # 執行轉換
    success = convert_markdown_to_html(input_file, output_file)
    
    if success:
        print(f"🌐 您可以在瀏覽器中開啟 {output_file} 來檢視結果")
    else:
        print("💡 請確保 Markdown 檔案存在且格式正確")