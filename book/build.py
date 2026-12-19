"""Build the Bangla AI learning platform.

    python book/build.py

Chapters live in book/src/NN-slug.md, deep-dive topics in book/src/topics/N-slug.md.
Output: book/*.html for chapters and topics, and the site home page ../index.html.
"""
import html
import pathlib
import re

import markdown

here = pathlib.Path(__file__).parent
root = here.parent
bn = str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯')
COLAB = 'https://colab.research.google.com/github/anjananoup/LearnWithYou/blob/main/book/jabbar.ipynb'
SITE = 'জব্বার মিয়ার AI পাঠশালা'

parts = {
    1: ('প্রথম ভাগ', 'মডেল কী জিনিস'),
    4: ('দ্বিতীয় ভাগ', 'যন্ত্র কীভাবে শেখে'),
    7: ('তৃতীয় ভাগ', 'সিদ্ধান্ত নেওয়া'),
    9: ('চতুর্থ ভাগ', 'নিউরাল নেটওয়ার্ক'),
    11: ('পঞ্চম ভাগ', 'নিজের মডেল'),
}


def read(f):
    meta, body = f.read_text().split('\n---\n', 1)
    m = {}
    for line in meta.strip().splitlines():
        k, v = line.split(':', 1)
        m[k.strip()] = v.strip()
    m['body'] = body
    return m


chapters, topics = [], []
for f in sorted((here / 'src').glob('*.md')):
    p = read(f)
    p['n'] = int(f.name[:2])
    p['slug'] = 'index' if p['n'] == 0 else f.stem
    p['kind'] = 'chapter'
    chapters.append(p)
for f in sorted((here / 'src' / 'topics').glob('*.md'), key=lambda f: int(f.name.split('-')[0])):
    p = read(f)
    p['n'] = int(f.name.split('-')[0])
    p['slug'] = 't-' + f.stem
    p['kind'] = 'topic'
    p['from'] = [int(x) for x in p.get('from', '').split(',') if x.strip()]
    topics.append(p)
by_num = {c['n']: c for c in chapters}


def num(n):
    return str(n).translate(bn)


def nav(cur, chp=''):
    out = []
    for c in chapters:
        if c['n'] in parts:
            out.append(f'<li class="part">{parts[c["n"]][0]} · {parts[c["n"]][1]}</li>')
        label = '' if c['n'] == 0 else num(c['n'])
        aria = ' aria-current="page"' if c is cur else ''
        out.append(f'<li><a data-page="{c["slug"]}" href="{chp}{c["slug"]}.html"{aria}><b>{label}</b><span>{html.escape(c["short"])}</span></a></li>')
    out.append('<li class="part deep">গভীরে যাও · বিস্তারিত শাখা</li>')
    for t in topics:
        aria = ' aria-current="page"' if t is cur else ''
        out.append(f'<li><a data-page="{t["slug"]}" href="{chp}{t["slug"]}.html"{aria}><b>◆</b><span>{html.escape(t["short"])}</span></a></li>')
    return '\n'.join(out)


PROGRESS_JS = r'''
<script>
(function(){
  var KEY='lwy-done';
  function load(){try{return JSON.parse(localStorage.getItem(KEY)||'[]')}catch(e){return []}}
  function save(a){try{localStorage.setItem(KEY,JSON.stringify(a))}catch(e){}}
  function paint(){
    var done=load();
    document.querySelectorAll('[data-page]').forEach(function(a){
      a.classList.toggle('done',done.indexOf(a.dataset.page)>=0)});
    var b=document.getElementById('done-btn');
    if(b){var on=done.indexOf(b.dataset.slug)>=0;
      b.textContent=on?'✓ পড়া শেষ (আবার না-পড়া করতে চাপো)':'এই পাতা পড়া শেষ ✓';
      b.classList.toggle('on',on)}
    var bar=document.getElementById('prog-bar');
    if(bar){var total=+bar.dataset.total,n=done.filter(function(s){return /^\d\d-/.test(s)}).length;
      bar.style.width=Math.round(100*n/total)+'%';
      document.getElementById('prog-text').textContent=(n+' / '+total).replace(/\d/g,function(d){return '০১২৩৪৫৬৭৮৯'[d]})+' অধ্যায় শেষ';
      var next=document.querySelector('[data-chapter]:not(.done)');
      var go=document.getElementById('continue');
      if(go&&next){go.href=next.getAttribute('href');go.querySelector('span').textContent=next.dataset.title;}
      if(go&&!next){go.querySelector('span').textContent='সব অধ্যায় শেষ! এবার শাখাগুলো ঘুরে দেখো';go.href='#deep';}
    }
  }
  var b=document.getElementById('done-btn');
  if(b)b.onclick=function(){var d=load(),i=d.indexOf(b.dataset.slug);
    if(i>=0)d.splice(i,1);else d.push(b.dataset.slug);save(d);paint();};
  paint();
  var side=document.querySelector('nav.side');
  document.querySelectorAll('nav.side a').forEach(function(a){a.addEventListener('click',function(){side&&side.classList.remove('open')})});
})();
</script>'''


def page(p, body, prefix='', chp='', home='../index.html', up='../'):
    title = re.sub('<[^>]+>', '', p['title'])
    return f'''<!doctype html><html lang="bn"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · {SITE}</title><meta name="description" content="বাংলায় গল্পে গল্পে AI আর মেশিন লার্নিং শেখো">
<link rel="stylesheet" href="{prefix}style.css"></head>
<body><div class="menu"><button onclick="document.querySelector('nav.side').classList.toggle('open')" aria-label="অধ্যায়ের তালিকা">☰ অধ্যায়</button><a href="{home}"><b>{SITE}</b></a></div>
<div class="layout"><nav class="side" aria-label="অধ্যায়"><a class="brand" href="{home}">জব্বার মিয়ার <span>AI</span> পাঠশালা</a><small>গল্পে গল্পে মেশিন লার্নিং</small><ol>{nav(p, chp)}</ol>
<p class="side-links"><a href="{home}">⌂ মূল পাতা</a><a href="{up}glossary.html">শব্দের মানে</a><a href="{up}story.html">রবার্টের বিজ্ঞানমেলা</a><a href="{COLAB}">সব কোড Colab-এ</a></p></nav>
<main>{body}</main></div>{PROGRESS_JS}
</body></html>'''


def md(text):
    # hidden answers: let markdown inside <details> render (bold, lists, paragraphs)
    text = re.sub(r'<details>(?=\s*<summary>)', '<details markdown="1">', text)
    return markdown.markdown(text, extensions=['md_in_html', 'tables', 'fenced_code', 'toc'])


def deep_box(n):
    rel = [t for t in topics if n in t['from']]
    if not rel:
        return ''
    items = ''.join(f'<a class="deep-card" href="{t["slug"]}.html"><b>{t["short"]}</b><small>{t["subtitle"]}</small></a>' for t in rel)
    return f'<section class="deep-box"><h2 id="deeper">আরও গভীরে যাও</h2><p>এই অধ্যায়ের ধারণাগুলো নিয়ে বিস্তারিত শাখা:</p><div class="deep-grid">{items}</div></section>'


order = [c for c in chapters if c['n'] > 0] + topics
for p in chapters + topics:
    body = md(p['body'])
    if p['kind'] == 'chapter':
        i = chapters.index(p)
        prev = chapters[i - 1] if i else None
        nxt = chapters[i + 1] if i + 1 < len(chapters) else (topics[0] if topics else None)
        head = '' if p.get('cover') else f'<div class="kicker">অধ্যায় {num(p["n"])}</div><h1>{p["title"]}</h1><p class="subtitle">{p["subtitle"]}</p>'
        extra = deep_box(p['n'])
    else:
        i = topics.index(p)
        prev = topics[i - 1] if i else chapters[-1]
        nxt = topics[i + 1] if i + 1 < len(topics) else None
        back = ' · '.join(f'<a href="{by_num[n]["slug"]}.html">অধ্যায় {num(n)}: {by_num[n]["short"]}</a>' for n in p['from'])
        head = f'<div class="kicker">গভীরে যাও · শাখা {num(p["n"])}</div><h1>{p["title"]}</h1><p class="subtitle">{p["subtitle"]}</p><p class="backlinks">যুক্ত অধ্যায়: {back}</p>'
        extra = ''
    done = '' if p.get('cover') else f'<div class="done-row"><button id="done-btn" data-slug="{p["slug"]}" type="button">এই পাতা পড়া শেষ ✓</button></div>'

    def link(q, label, cls=''):
        return f'<a class="{cls}" href="{q["slug"]}.html"><small>{label}</small>{q["short"]}</a>'
    pager = '<div class="pager">' + (link(prev, '← আগে') if prev else '<span></span>') + (link(nxt, 'পরে →', 'next') if nxt else '<span></span>') + '</div>'
    (here / f'{p["slug"]}.html').write_text(page(p, head + body + extra + done + pager))

# ---------- home page (site root) ----------
cards = []
for c in chapters:
    if c['n'] == 0:
        continue
    if c['n'] in parts:
        if cards:
            cards.append('</div></section>')
        a, b = parts[c['n']]
        cards.append(f'<section class="path-part"><h3><span>{a}</span>{b}</h3><div class="path-grid">')
    cards.append(f'<a class="ch-card" data-page="{c["slug"]}" data-chapter data-title="অধ্যায় {num(c["n"])}: {html.escape(c["short"])}" href="book/{c["slug"]}.html"><b>{num(c["n"])}</b><span><strong>{c["title"]}</strong><small>{c["subtitle"]}</small></span></a>')
cards.append('</div></section>')
deep = ''.join(f'<a class="deep-card big" data-page="{t["slug"]}" href="book/{t["slug"]}.html"><b>◆ {t["short"]}</b><small>{t["subtitle"]}</small><em>অধ্যায় {", ".join(num(n) for n in t["from"])} এর সঙ্গে</em></a>' for t in topics)
n_ch = len(chapters) - 1
home_body = f'''
<header class="hero">
<p class="kicker">বাংলায় AI শেখার প্ল্যাটফর্ম</p>
<h1>জব্বার মিয়ার <span>AI</span> পাঠশালা</h1>
<p class="lead">রাজশাহীর আমের আড়ত থেকে নিউরাল নেটওয়ার্ক। গল্পে গল্পে, নিজের ভাষায়, একদম শুরু থেকে আর্টিফিশিয়াল ইন্টেলিজেন্স শেখো। প্রোগ্রামিং বা ক্যালকুলাস আগে জানা লাগবে না।</p>
<div class="hero-btns"><a class="btn" href="book/index.html">শুরু থেকে পড়ো →</a><a class="btn ghost" id="continue" href="book/01-ai-ki.html">চালিয়ে যাও: <span>অধ্যায় ১</span></a></div>
<div class="progress"><div class="bar"><i id="prog-bar" data-total="{n_ch}"></i></div><small id="prog-text">০ / {num(n_ch)} অধ্যায় শেষ</small><small class="note">অগ্রগতি শুধু এই ব্রাউজারে জমা থাকে।</small></div>
</header>

<section class="how">
<div><b>১</b><strong>গল্প পড়ো</strong><small>প্রতিটা অধ্যায় জব্বার মিয়ার একটা সমস্যা দিয়ে শুরু। রানা সমাধান খুঁজতে গিয়ে একটা নতুন ধারণা শেখায়।</small></div>
<div><b>২</b><strong>নিজে ভাবো</strong><small>বেগুনি বাক্সে থামো। উত্তর দেখার আগে খাতায় লেখো। ভুল থেকেই শেখা।</small></div>
<div><b>৩</b><strong>কোড চালাও</strong><small>সব কোড Colab-এ তৈরি আছে। একটা সংখ্যা বদলে দেখো কী হয়।</small></div>
<div><b>৪</b><strong>গভীরে যাও</strong><small>কোনো বিষয় আরও বুঝতে চাইলে নিচের শাখাগুলো খোলো: ম্যাট্রিক্স, ডিসিশন ট্রি, মডেল যাচাই, CNN, ট্রান্সফর্মার, LLM কাজে লাগানো।</small></div>
</section>

<h2 id="path">শেখার পথ · {num(n_ch)}টি অধ্যায়</h2>
<p>ক্রম মেনে পড়ো। প্রতিটা অধ্যায় আগেরটার ওপর দাঁড়িয়ে। শেষে নিজের হাতে একটা নিউরাল নেটওয়ার্ক বানিয়ে হাতের লেখা অঙ্ক চেনাবে আর টিউন করে ৯৮% নির্ভুলতায় নেবে।</p>
{''.join(cards)}

<h2 id="deep">গভীরে যাও · বিস্তারিত শাখা</h2>
<p>মূল অধ্যায়ে যে বিষয়গুলো সংক্ষেপে এসেছে, এখানে সেগুলো আলাদা করে, ধীরে, উদাহরণসহ। যেকোনো সময় পড়া যায়, তবে পাশে লেখা অধ্যায়গুলো পড়া থাকলে সহজ হবে।</p>
<div class="deep-grid">{deep}</div>

<h2 id="tools">হাতে-কলমে চর্চা</h2>
<div class="tool-grid">
<a href="{COLAB}"><b>💻 সব কোড Colab-এ</b><small>বইয়ের প্রতিটা কোড ক্রম মেনে, ব্রাউজারেই চালাও</small></a>
<a href="story.html"><b>🔬 রবার্টের বিজ্ঞানমেলা</b><small>১৮ পর্বের ইন্টারঅ্যাকটিভ গল্প, স্লাইডার আর বোর্ডে পরীক্ষা</small></a>
<a href="practice.html"><b>✏️ অনুশীলন</b><small>৭২টি ছোট পাঠ আর প্রশ্ন</small></a>
<a href="app.html"><b>🖌️ অক্ষর আঁকার অ্যাপ</b><small>নিজে অক্ষর এঁকে মডেলকে চেনাও</small></a>
<a href="glossary.html"><b>📚 শব্দের মানে</b><small>৩৫টি AI পরিভাষার সহজ বাংলা ব্যাখ্যা</small></a>
</div>

<footer class="foot"><p>বিনামূল্যে, উন্মুক্ত। ভুল পেলে বা নতুন অধ্যায়ের প্রস্তাব থাকলে <a href="https://github.com/anjananoup/LearnWithYou">GitHub-এ</a> জানাও।</p></footer>
'''
home = {'title': SITE, 'short': 'মূল পাতা', 'slug': 'home'}
out = page(home, home_body, prefix='book/', chp='book/', home='index.html', up='')
out = out.replace('<main>', '<main class="home">')
(root / 'index.html').write_text(out)
print(len(chapters), 'chapters,', len(topics), 'topics, home page built')
