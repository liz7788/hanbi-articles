"""
涵彬生技 方格子 SEO 導流站生成器
讀取 articles.txt，自動生成 index.html + sitemap.xml
用法：python generate_site.py
"""
import os
from datetime import datetime

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ARTICLES_FILE = os.path.join(SCRIPT_DIR, "articles.txt")
OUTPUT_DIR = SCRIPT_DIR

SITE_URL = "https://liz7788.github.io/hanbi-articles/"
SITE_TITLE = "涵彬生技｜化妝品代工・PIF 專業知識站"
SITE_DESC = "涵彬生技的方格子文章總整理，PIF產品資訊檔案、保養品代工、香氛代工等專業知識，幫品牌商搞懂法規與流程。"
VOCUS_URL = "https://vocus.cc/salon/hanbi"  # 改成你的方格子 salon URL


def load_articles():
    """從 articles.txt 讀取文章列表"""
    articles = []
    with open(ARTICLES_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if " | " in line:
                title, url = line.rsplit(" | ", 1)
                articles.append({"title": title.strip(), "url": url.strip()})
    return articles


def categorize(articles):
    """把文章分類"""
    categories = {}
    for a in articles:
        title = a["title"]
        if any(k in title for k in ["PIF", "產品資訊檔案", "SA", "MoS", "PET", "毒理", "不純物", "安定性", "退件", "罰則"]):
            cat = "PIF 產品資訊檔案"
        elif any(k in title for k in ["香水", "香氛", "擴香", "精油", "體香"]):
            cat = "香氛代工"
        elif any(k in title for k in ["保養", "面膜", "精華液", "面霜", "乳液"]):
            cat = "保養品代工"
        elif any(k in title for k in ["洗面乳", "洗髮", "沐浴", "清潔"]):
            cat = "清潔用品代工"
        elif any(k in title for k in ["OEM", "ODM", "代工", "自創品牌"]):
            cat = "品牌創業知識"
        else:
            cat = "其他專業知識"
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(a)
    return categories


def generate_html(articles, categories):
    """生成 index.html"""
    today = datetime.now().strftime("%Y-%m-%d")

    cat_sections = ""
    for cat, items in categories.items():
        links = ""
        for a in items:
            links += f'<li><a href="{a["url"]}" target="_blank" rel="noopener">{a["title"]}</a></li>\n'
        cat_sections += f"""
    <section>
      <h2>{cat}</h2>
      <ul>
{links}      </ul>
    </section>
"""

    html = f"""<!DOCTYPE html>
<html lang="zh-TW">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{SITE_TITLE}</title>
  <meta name="description" content="{SITE_DESC}">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{SITE_URL}">
  <meta property="og:title" content="{SITE_TITLE}">
  <meta property="og:description" content="{SITE_DESC}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{SITE_URL}">
  <style>
    * {{ margin: 0; padding: 0; box-sizing: border-box; }}
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; line-height: 1.7; color: #333; max-width: 800px; margin: 0 auto; padding: 20px; background: #fafafa; }}
    h1 {{ font-size: 1.6em; margin-bottom: 8px; color: #1a1a1a; }}
    .subtitle {{ color: #666; margin-bottom: 30px; font-size: 0.95em; }}
    h2 {{ font-size: 1.2em; margin: 25px 0 10px; padding: 8px 12px; background: #fff; border-left: 4px solid #7a9e7e; border-radius: 4px; }}
    ul {{ list-style: none; padding: 0; }}
    li {{ margin: 6px 0; }}
    a {{ color: #7a9e7e; text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
    section {{ margin-bottom: 15px; }}
    .footer {{ margin-top: 40px; padding-top: 20px; border-top: 1px solid #ddd; color: #999; font-size: 0.85em; }}
  </style>
</head>
<body>
  <h1>涵彬生技｜專業知識總整理</h1>
  <p class="subtitle">所有文章都在<a href="{VOCUS_URL}">方格子 vocus</a>，這裡是快速導覽。共 {len(articles)} 篇文章，持續更新中。</p>
{cat_sections}
  <div class="footer">
    <p>最後更新：{today}｜所有文章發布在<a href="{VOCUS_URL}">方格子 vocus</a></p>
  </div>
</body>
</html>"""

    output_path = os.path.join(OUTPUT_DIR, "index.html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"index.html 已生成（{len(articles)} 篇文章）")


def generate_sitemap(articles):
    """生成 sitemap.xml"""
    today = datetime.now().strftime("%Y-%m-%d")

    urls = f"""  <url>
    <loc>{SITE_URL}</loc>
    <lastmod>{today}</lastmod>
    <priority>1.0</priority>
  </url>
"""
    for a in articles:
        urls += f"""  <url>
    <loc>{a['url']}</loc>
    <lastmod>{today}</lastmod>
    <priority>0.8</priority>
  </url>
"""

    sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls}</urlset>"""

    output_path = os.path.join(OUTPUT_DIR, "sitemap.xml")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(sitemap)
    print(f"sitemap.xml 已生成（{len(articles) + 1} 個 URL）")


if __name__ == "__main__":
    articles = load_articles()
    if not articles:
        print("articles.txt 裡還沒有文章（都是註解狀態）")
        print("發布文章後，把 articles.txt 裡的 # 刪掉，貼上 URL，再跑一次")
        exit(0)
    categories = categorize(articles)
    generate_html(articles, categories)
    generate_sitemap(articles)
    print("完成！接下來跑 git add . && git commit && git push 就會自動更新")
