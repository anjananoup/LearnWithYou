"""Build the Bangla AI book: python book/build.py"""
import markdown, pathlib, re, html
here=pathlib.Path(__file__).parent
src=sorted((here/'src').glob('*.md'))
bn=str.maketrans('0123456789','০১২৩৪৫৬৭৮৯')
parts={0:'শুরুর কথা',1:'প্রথম ভাগ · মডেল কী জিনিস',4:'দ্বিতীয় ভাগ · যন্ত্র কীভাবে শেখে',7:'তৃতীয় ভাগ · সিদ্ধান্ত নেওয়া',9:'চতুর্থ ভাগ · নিউরাল নেটওয়ার্ক',11:'পঞ্চম ভাগ · নিজের মডেল',}
pages=[]
for f in src:
    text=f.read_text()
    meta,body=text.split('\n---\n',1)
    m=dict(l.split(':',1) for l in meta.strip().splitlines())
    m={k.strip():v.strip() for k,v in m.items()}
    n=int(f.name[:2]);slug='index' if n==0 else f.stem
    pages.append(dict(n=n,slug=slug,body=body,**m))
def nav(cur):
    out=[]
    for p in pages:
        if p['n'] in parts: out.append(f'<li class="part">{parts[p["n"]]}</li>')
        num='' if p['n']==0 else str(p['n']).translate(bn)
        cur_attr=' aria-current="page"' if p is cur else ''
        out.append(f'<li><a href="{p["slug"]}.html"{cur_attr}><b>{num}</b>{html.escape(p["short"])}</a></li>')
    return '\n'.join(out)
for i,p in enumerate(pages):
    body=markdown.markdown(p['body'],extensions=['md_in_html','tables','fenced_code','toc'])
    prev=pages[i-1] if i else None; nxt=pages[i+1] if i+1<len(pages) else None
    pager='<div class="pager">'
    pager+=f'<a href="{prev["slug"]}.html"><small>← আগের অধ্যায়</small>{prev["short"]}</a>' if prev else '<span></span>'
    pager+=f'<a class="next" href="{nxt["slug"]}.html"><small>পরের অধ্যায় →</small>{nxt["short"]}</a>' if nxt else '<span></span>'
    pager+='</div>'
    kicker='' if p['n']==0 else f'<div class="kicker">অধ্যায় {str(p["n"]).translate(bn)}</div>'
    head='' if p.get('cover') else f'{kicker}<h1>{p["title"]}</h1><p class="subtitle">{p["subtitle"]}</p>'
    page=f'''<!doctype html><html lang="bn"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(re.sub("<[^>]+>","",p["title"]))} · জব্বার মিয়ার AI পাঠশালা</title><link rel="stylesheet" href="style.css"></head>
<body><div class="menu"><button onclick="document.querySelector('nav.side').classList.toggle('open')" aria-label="অধ্যায়ের তালিকা">☰ অধ্যায়</button><b>জব্বার মিয়ার AI পাঠশালা</b></div>
<div class="layout"><nav class="side" aria-label="অধ্যায়"><a class="brand" href="index.html">জব্বার মিয়ার <span>AI</span> পাঠশালা</a><small>গল্পে গল্পে মেশিন লার্নিং</small><ol>{nav(p)}</ol>
<p style="margin-top:20px"><a href="../index.html">রবার্টের বিজ্ঞানমেলা →</a><br><a href="https://colab.research.google.com/github/anjananoup/LearnWithYou/blob/main/book/jabbar.ipynb">সব কোড Colab-এ চালাও →</a></p></nav>
<main>{head}{body}{pager}</main></div>
<script>document.querySelectorAll('nav.side a').forEach(a=>a.onclick=()=>document.querySelector('nav.side').classList.remove('open'))</script>
</body></html>'''
    (here/f'{p["slug"]}.html').write_text(page)
print(len(pages),'pages built')
