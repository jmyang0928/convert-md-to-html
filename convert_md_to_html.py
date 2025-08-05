import markdown
from pygments.formatters import HtmlFormatter
import os
import sys
import re
import unicodedata

def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text)
    text = re.sub(r"[^\w\s-]", "", text, flags=re.U).strip().lower()
    return re.sub(r"[-\s]+", "-", text)

def convert_markdown_to_html(input_file="note.md", output_file="index.html"):
    if not os.path.exists(input_file):
        print(f"❌ 找不到檔案 {input_file}")
        return False

    try:
        with open(input_file, "r", encoding="utf-8") as f:
            md_content = f.read()

        html_body = markdown.markdown(
            md_content,
            extensions=[
                "fenced_code",
                "codehilite",
                "tables",
                "toc",
                "extra",
                "nl2br",
            ],
            extension_configs={
                "codehilite": {"use_pygments": True, "css_class": "codehilite"},
                "toc": {"permalink": False},
            },
        )

        pygments_css = HtmlFormatter(style="native").get_style_defs(".codehilite")

        # ---------- CSS ----------
        css_style = f"""
<style>
/* ===== 版面基礎 ===== */
body {{
    margin: 0;
    font-family: "Segoe UI","Noto Sans TC","Microsoft YaHei",sans-serif;
    color: #2c3e50;
}}
body.toc-open #toc-toggle::after {{ content: "✕"; }}
body:not(.toc-open) #toc-toggle::after {{ content: "☰"; }}

/* -------- TOC 相關 -------- */
.toc-pane {{
    position: fixed;
    top: 0;
    left: 0;
    width: 300px;
    height: 100vh;
    overflow-y: auto;
    background: #f8f9fa;         /* 明顯灰底 */
    border-right: 2px solid #e0e0e0;
    box-shadow: 2px 0 10px rgba(0,0,0,.08);
    padding: 80px 24px 40px;
    box-sizing: border-box;
    transform: translateX(0);     /* 預設開啟 */
    transition: transform .3s;
    z-index: 1000;
}}
body:not(.toc-open) .toc-pane {{
    transform: translateX(-100%);
}}

.toc-pane h2 {{ margin-top: 0; font-size: 1.25rem; }}
#toc-list {{ list-style:none; padding-left:0; }}
#toc-list li {{ line-height:1.6; }}
#toc-list a {{ color:#34495e; text-decoration:none; transition:color .2s; }}
#toc-list a:hover {{ color:#3498db; }}

/* -------- 右側內容區 -------- */
.wrapper {{
    display: flex;
}}
.markdown-body {{
    flex: 1;
    max-width: 1000px;
    width: 100%;
    margin: 0 auto;
    padding: 40px;
    line-height: 1.8;
    box-sizing: border-box;
    transition: padding .3s, max-width .3s;
}}

/* ---------- 新增：TOC 開啟時把文章置中於「剩餘」寬度 ---------- */
@media (min-width: 1024px) {{          /* 只在桌機寬度套用 */
  body.toc-open .markdown-body {{
      /* 260px = TOC 寬度
         (100% - 260px - 1000px) / 2 = 剩餘寬度的一半
         若視窗 < 1260px，calc 會變負值 → browser 會自動捨去，文章仍緊貼右側 */
      margin-left: calc(260px + max(0px, (100% - 1500px) / 2));
      margin-right: auto;            /* 讓右邊維持自適應收縮 */
  }}
}}


@media (max-width:768px){{
    .toc-pane{{width:200px;}}
    .markdown-body{{padding:24px;}}
}}

/* ------- 當目錄打開時 ------- */
body.toc-open .markdown-body {{
    max-width: 1000px;   /* 仍受控於右側寬度 */
}}

/* TOC 開關按鈕 */
#toc-toggle {{
    position: fixed;
    top: 20px;
    left: 20px;
    width: 44px;
    height: 44px;
    border: none;
    border-radius: 8px;
    background: #3498db;
    color: #fff;
    font-size: 24px;
    cursor: pointer;
    box-shadow: 0 2px 6px rgba(0,0,0,.2);
    z-index: 1100;
    transition: background .2s;
}}
#toc-toggle:hover {{ background:#2980b9; }}

/* ===== 你原本的樣式（標題、表格、程式碼…） ===== */
h1, h2, h3, h4, h5, h6 {{ color:#1a1a1a;margin-top:2em;margin-bottom:1em;font-weight:600; }}
h1 {{border-bottom:3px solid #3498db;padding-bottom:10px;font-size:2.2em;}}
h2 {{border-bottom:2px solid #e0e0e0;padding-bottom:8px;font-size:1.8em;}}
h3 {{color:#34495e;font-size:1.4em;}}
p {{margin-bottom:1.2em;text-align:justify;}}
blockquote {{
    border-left:4px solid #3498db;padding:12px 20px;margin:1.5em 0;
    background:#f8f9fa;color:#555;border-radius:0 4px 4px 0;font-style:italic;
}}
ul,ol{{margin:1em 0;padding-left:2em;}} li{{margin-bottom:.5em;}}
table{{border-collapse:collapse;width:100%;margin:1.5em 0;
       box-shadow:0 2px 8px rgba(0,0,0,.1);}}
th,td{{border:1px solid #ddd;padding:12px;text-align:left;}}
th{{background:#3498db;color:#fff;font-weight:600;}}
tr:nth-child(even){{background:#f2f2f2;}}
tr:hover{{background:#e8f4f8;}}
code{{background:#f1f2f6;padding:3px 6px;border-radius:4px;font-family:"Fira Code","JetBrains Mono","Consolas",monospace;font-size:.9em;color:#e74c3c;border:1px solid #e0e0e0;cursor:pointer;transition:.2s;}}
code:hover{{background:#e8f4f8;}}
.code-container{{position:relative;margin:1.5em 0;}}
pre{{margin:0;overflow-x:auto;}}
.codehilite{{background:#282828;color:#f8f8f2;border-radius:8px;padding:45px 20px 20px;overflow-x:auto;font-size:14px;line-height:1.6;
            box-shadow:0 4px 12px rgba(0,0,0,.15);border:1px solid #404040;}}
.codehilite code{{background:none;padding:0;border:none;color:inherit;}}
.codehilite .hll{{background:transparent!important;}}
.copy-btn{{position:absolute;top:10px;right:10px;background:#555;color:#fff;border:none;padding:6px 12px;border-radius:4px;cursor:pointer;font-size:12px;transition:.2s;z-index:10;}}
.copy-btn:hover{{background:#3498db;transform:translateY(-1px);}}
.copy-btn.copied{{background:#27ae60;}}
.toast{{position:fixed;top:50px;left:50%;transform:translateX(-50%);background:#27ae60;color:#fff;padding:12px 24px;border-radius:6px;font-size:14px;box-shadow:0 4px 12px rgba(0,0,0,.2);z-index:2000;opacity:0;transition:.3s;pointer-events:none;}}
.toast.show{{opacity:1;}}
hr{{border:none;height:2px;background:linear-gradient(to right,#3498db,#e74c3c);margin:2em 0;}}
{pygments_css}
</style>"""

        # ---------- JS ----------
        js_script = """
<script>
function showToast(msg,dur=2000){
  const old=document.querySelector('.toast');if(old)old.remove();
  const t=document.createElement('div');t.className='toast';t.textContent=msg;document.body.appendChild(t);
  setTimeout(()=>t.classList.add('show'),100);
  setTimeout(()=>{t.classList.remove('show');setTimeout(()=>t.remove(),300);},dur);
}
async function copyText(text){
  try{await navigator.clipboard.writeText(text);return true;}
  catch(e){const ta=document.createElement('textarea');ta.value=text;ta.style.position='fixed';ta.style.opacity='0';document.body.appendChild(ta);ta.select();const ok=document.execCommand('copy');ta.remove();return ok;}
}
document.addEventListener('DOMContentLoaded',()=>{
  /* copy buttons */
  document.querySelectorAll('.codehilite').forEach(block=>{
    const wrap=document.createElement('div');wrap.className='code-container';
    block.parentNode.insertBefore(wrap,block);wrap.appendChild(block);
    const btn=document.createElement('button');btn.className='copy-btn';btn.textContent='複製';
    btn.addEventListener('click',async()=>{
      const code=block.querySelector('code')||block;
      if(await copyText(code.textContent)){btn.textContent='已複製！';btn.classList.add('copied');showToast('程式碼已複製');setTimeout(()=>{btn.textContent='複製';btn.classList.remove('copied');},2000);}
      else showToast('複製失敗',3000);
    });wrap.appendChild(btn);
  });
  /* inline code */
  document.querySelectorAll('p code,li code,td code,th code').forEach(code=>{
    if(code.closest('.codehilite'))return;
    code.title='點擊複製';
    code.addEventListener('click',async()=>{
      if(await copyText(code.textContent)){showToast('程式碼已複製');code.style.background='#27ae60';code.style.color='#fff';setTimeout(()=>code.removeAttribute('style'),200);}
      else showToast('複製失敗',3000);
    });
  });
  /* toc toggle */
  const btn=document.getElementById('toc-toggle');
  btn.addEventListener('click',()=>document.body.classList.toggle('toc-open'));
  /* build toc */
  const toc=document.getElementById('toc-list');
  document.querySelectorAll('.markdown-body h1,.markdown-body h2,.markdown-body h3,.markdown-body h4,.markdown-body h5,.markdown-body h6').forEach(h=>{
    if(!h.id)h.id=h.textContent.trim().toLowerCase().replace(/[^\\w\\u4e00-\\u9fa5\\s-]/g,'').replace(/\\s+/g,'-');
    const li=document.createElement('li');li.style.marginLeft=(+h.tagName[1]-1)*12+'px';
    const a=document.createElement('a');a.href='#'+h.id;a.textContent=h.textContent;li.appendChild(a);toc.appendChild(li);
  });
  /* ========= 新增：外部連結強制開新分頁並自動切換 ========= */
  const links = document.querySelectorAll('.markdown-body a[href]');
  links.forEach(link => {
    const href = link.getAttribute('href');
  if (!href || href.startsWith('#')) return;      // 保留內部錨點
    link.setAttribute('target', '_blank');          // 雙保險
    link.setAttribute('rel', 'noopener');
    link.addEventListener('click', (e) => {
        e.preventDefault();                           // 阻止預設行為
        window.open(link.href, '_blank');             // 新分頁並立即聚焦
    });
  });
});
</script>"""

        # ---------- HTML ----------
        full_html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Markdown 預覽</title>
{css_style}
</head>
<body class="toc-open">  <!-- **預設展開 TOC** -->
<button id="toc-toggle" aria-label="切換目錄"></button>
<div class="wrapper">
  <nav class="toc-pane"><h2>目錄</h2><ul id="toc-list"></ul></nav>
  <article class="markdown-body">
{html_body}
  </article>
</div>
{js_script}
</body>
</html>"""

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(full_html)

        print(f"✅ 已生成 HTML：{output_file}")
        return True

    except Exception as e:
        print(f"❌ 發生錯誤：{e}")
        return False

if __name__ == "__main__":
    in_file = sys.argv[1] if len(sys.argv) > 1 else "note.md"
    out_file = sys.argv[2] if len(sys.argv) > 2 else "index.html"
    if convert_markdown_to_html(in_file, out_file):
        print(f"🌐 打開 {out_file} 觀察效果吧！")
