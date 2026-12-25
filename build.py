"""Generates index.html, zh/index.html and 404.html. Run: python3 build.py"""
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://wohan.tech"
EMAIL = "contact@wohan.tech"

MARK = '<svg viewBox="0 0 40 26" aria-hidden="true"><path d="M3 0v13a8.5 8.5 0 0 0 17 0V0M20 13a8.5 8.5 0 0 0 17 0V0" fill="none" stroke="currentColor" stroke-width="5"/></svg>'
WAVES = '''<svg class="waves" aria-hidden="true"><defs><pattern id="w" width="56" height="28" patternUnits="userSpaceOnUse"><path d="M0 0a28 28 0 0 0 56 0M-28 0a28 28 0 0 0 28 28a28 28 0 0 0 28-28M28 0a28 28 0 0 0 28 28" fill="none" stroke="currentColor" stroke-width="2"/></pattern></defs><rect width="100%" height="100%" fill="url(#w)"/></svg>'''

# Photos in assets/img: CC0 or US-government public domain, commercial use allowed, no credit required.
# Third-party logos were retouched out of hero-development, hero-hardware, hardware and hero-trade. Sources (commons = commons.wikimedia.org/wiki/File:...):
#   hero-consulting, og   commons Hong_Kong,_Part_1_-_HongKong8660.jpg
#   hero-development      images.nasa.gov/details/ARC-2008-ACD08-0272-004
#   hero-hardware, hardware   commons Embedded_World_2016,_HiSilicon_Kirin_6220.jpg (HiKey development board; angled and darkened)
#   hero-trade, trade     commons Colombo_Express_in_Altenwerder_at_night-799096.jpeg
#   consulting            commons Hong_Kong,_Part_1_-_HongKong8673.jpg
#   development           commons Colorful_lines_of_code_(Unsplash).jpg
#   ferry                 commons Hong_Kongs_Victoria_Habour._(22084710052).jpg
SERVICE_IMGS = ["consulting", "development", "hardware", "trade"]

EN = dict(
  lang="en", path="/", other=("/zh/", "zh-Hans", "中文"),
  title="Wohan Tech Limited | Technology consulting and development, Hong Kong",
  desc="Wohan Tech Limited is a Hong Kong company providing technology consulting, technology development, software and hardware development, and technology import and export.",
  brand="Wohan Tech", skip="Skip to content",
  nav=[("#services","Services"),("#work","How we work"),("#company","Contact")],
  h1="Technology consulting and development, from Hong Kong.",
  lede="Wohan Tech Limited helps small, mid-sized and early-stage companies plan, build and maintain software, AI applications and connected hardware, and bring technology across borders.",
  ui=dict(region="Our services", more="Learn more", pause="Pause slideshow", play="Play slideshow"),
  alt=dict(ferry="A green and white Star Ferry crossing Victoria Harbour",
    hero=["Hong Kong Island skyline at night across Victoria Harbour","A long row of supercomputer cabinets","A green development board with chips, connectors and a heat sink","Container cranes and a cargo ship reflected in the water at night"],
    services=["The convention centre and Central Plaza in Wan Chai at dusk","Source code on a monitor","Close-up of a wireless module and antenna connector on a circuit board","Three container cranes at night"]),
  sh="Services", si="Four lines of business. A project can use one of them or run through all four.",
  services=[
    ("Technology consulting","We review the systems you have, tell you what is worth changing, and set out a plan your team can carry out.",["Architecture assessment","Cloud platform planning","System optimisation","Technical management advice"]),
    ("Technology development","We turn a business need into working technology, including AI features built into the tools your staff and customers already use.",["AI application development","Large language model integration","Enterprise system design","Technology transfer and related services"]),
    ("Software and hardware development","We develop mobile, web and back-end software, and the firmware and companion apps that connected devices depend on.",["Mobile and web applications","Back-end and cloud services","Device firmware and connectivity","Testing, deployment and support"]),
    ("Technology import and export","We help clients license, source and transfer software, equipment and technical know-how between markets, in line with the rules that apply in each.",["Technology licensing and transfer","Cross-border technical services","Software and equipment sourcing","Technical documentation and handover"]),
  ],
  wh="How we work", wi="We work project by project, under a written contract, with delivery split into agreed stages.",
  steps=[("Understand the need","We talk through the goal, the constraints and what already exists."),
         ("Design the solution","You receive a technical proposal with scope, stages and cost."),
         ("Build and test","We develop in stages, and you review working results at each one."),
         ("Deliver and maintain","We deploy, hand over, and stay available for maintenance and improvements.")],
  ch="Who we work with",
  cp=["We work with technology and internet companies, AI businesses, and established companies upgrading how they operate.",
      "We serve Hong Kong, mainland China and North America. From Hong Kong, we can work with teams in all three markets in English and Chinese."],
  coh="Company and contact", coi="Wohan Tech Limited is a private company limited by shares, incorporated in Hong Kong under the Companies Ordinance (Cap. 622).",
  dl=[("Legal name","WOHAN TECH LIMITED"),("Chinese name",'<span lang="zh-Hans">沃含科技有限公司</span>'),("Business Registration No.","80646876"),
      ("Date of incorporation","16 June 2026"),("Registered office","Room 2705, 27/F, China Resources Building, 26 Harbour Road, Wanchai, Hong&nbsp;Kong")],
  email="Email", foot="© 2026 Wohan Tech Limited. All rights reserved.", place="Wanchai, Hong Kong")

ZH = dict(
  lang="zh-Hans", path="/zh/", other=("/", "en", "English"),
  title="沃含科技有限公司 | 香港技术咨询与技术开发",
  desc="沃含科技有限公司是一家香港公司，业务包括技术咨询、技术开发、软硬件开发以及技术进出口。",
  brand="沃含科技", skip="跳到正文",
  nav=[("#services","业务范围"),("#work","合作方式"),("#company","联系我们")],
  h1="立足香港的|技术咨询与|技术开发公司",
  lede="沃含科技有限公司为中小型企业和初创企业规划、开发并维护软件系统、人工智能应用和智能硬件，并协助技术跨境流通。",
  ui=dict(region="业务介绍", more="了解更多", pause="暂停轮播", play="播放轮播"),
  alt=dict(ferry="驶过维多利亚港的绿白色天星小轮",
    hero=["维多利亚港对岸的港岛夜景","一长排超级计算机机柜","绿色开发板，上面有芯片、接口和散热片","夜色中倒映在水面的集装箱岸吊与货轮"],
    services=["黄昏时分的湾仔会展中心与中环广场","显示器上的源代码","电路板上的无线模块与天线接口特写","夜间的三座集装箱岸吊"]),
  sh="业务范围", si="四项业务，可以单独委托，也可以贯穿同一个项目。",
  services=[
    ("技术咨询","评估现有系统，指出值得改动的地方，并给出团队可以执行的方案。",["技术架构评估","云平台应用规划","系统优化建议","技术管理咨询"]),
    ("技术开发","把业务需求变成可用的技术，包括在员工和客户常用的工具里加入人工智能能力。",["人工智能应用开发","大语言模型集成","企业应用系统设计","技术转让及相关服务"]),
    ("软硬件开发","开发移动端、网页端和后端软件，以及智能设备所需的固件和配套应用。",["移动应用与网站开发","后端与云服务","设备固件与连接","测试、部署与支持"]),
    ("技术进出口","协助客户在不同市场之间许可、采购和转让软件、设备与技术，并遵守各地适用的规定。",["技术许可与转让","跨境技术服务","软件与设备采购","技术文档与交接"]),
  ],
  wh="合作方式", wi="以项目制合作，签订书面合同，按约定阶段交付。",
  steps=[("需求对接","了解目标、限制条件和现有基础。"),("方案设计","提交技术方案，写明范围、阶段和费用。"),
         ("开发测试","分阶段开发，每个阶段都可以查看实际成果。"),("交付维护","完成部署和交接，并提供后续维护与优化。")],
  ch="服务对象",
  cp=["我们服务科技企业、互联网企业、人工智能企业，以及需要数字化升级的传统企业。",
      "服务范围覆盖中国香港、中国内地和北美。公司设在香港，可以用中英文与各地团队协作。"],
  coh="公司与联系方式", coi="沃含科技有限公司是根据香港《公司条例》（第 622 章）注册成立的私人股份有限公司。",
  dl=[("公司名称","沃含科技有限公司"),("英文名称",'<span lang="en">WOHAN TECH LIMITED</span>'),("商业登记号码","80646876"),
      ("成立日期","2026 年 6 月 16 日"),("注册办事处","香港湾仔港湾道 26 号华润大厦 27 楼 2705 室")],
  email="电邮", foot="© 2026 沃含科技有限公司 Wohan Tech Limited", place="香港湾仔")

def head(d, extra=""):
    return f'''<!doctype html>
<html lang="{d['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(d['title'])}</title>
<meta name="description" content="{e(d['desc'])}">
<meta name="theme-color" content="#0b4f42">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css">
{extra}</head>
<body>
'''

def page(d):
    o, olang, oname = d["other"]
    dl = d["dl"] + ([(d["email"], f'<a href="mailto:{EMAIL}">{EMAIL}</a>')] if EMAIL else [])
    extra = f'''<link rel="canonical" href="{SITE}{d['path']}">
<link rel="alternate" hreflang="en" href="{SITE}/">
<link rel="alternate" hreflang="zh-Hans" href="{SITE}/zh/">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(d['title'])}">
<meta property="og:description" content="{e(d['desc'])}">
<meta property="og:url" content="{SITE}{d['path']}">
<meta property="og:image" content="{SITE}/assets/img/og.jpg">
'''
    h1 = "".join(f'<span class="nb">{e(x)}</span>' for x in d['h1'].split('|')) if '|' in d['h1'] else e(d['h1'])
    services = "".join(f'<article class="service" id="{img}"><img src="/assets/img/{img}.webp" width="1200" height="800" alt="{e(alt)}" loading="lazy"><div><h3>{e(t)}</h3><p>{e(p)}</p></div><ul>{"".join(f"<li>{e(x)}</li>" for x in l)}</ul></article>\n' for (t, p, l), img, alt in zip(d["services"], SERVICE_IMGS, d["alt"]["services"]))
    slides = "".join(f'''<div class="slide{' on' if i == 0 else ''}" role="group" aria-roledescription="slide" aria-label="{i+1} / 4"><picture><source media="(max-width:700px)" srcset="/assets/img/hero-{img}-m.webp"><img src="/assets/img/hero-{img}-1600.webp" srcset="/assets/img/hero-{img}-1600.webp 1600w, /assets/img/hero-{img}-2880.webp 2880w" sizes="100vw" alt="{e(alt)}" fetchpriority="{'high' if i == 0 else 'low'}"></picture>
<div class="wrap copy"><p class="big">{e(t)}</p><p class="sub">{e(p)}</p><a class="more" href="#{img}">{d['ui']['more']}</a></div></div>
''' for i, ((t, p, l), img, alt) in enumerate(zip(d["services"], SERVICE_IMGS, d["alt"]["hero"])))
    tabs = "".join(f'<button type="button">{e(t)}</button>' for t, p, l in d["services"])
    steps = "".join(f"<li><h3>{e(t)}</h3><p>{e(p)}</p></li>\n" for t, p in d["steps"])
    nav = "".join(f'<a href="{h}">{e(t)}</a>' for h, t in d["nav"])
    rows = "".join(f"<div><dt>{e(k)}</dt><dd>{v}</dd></div>\n" for k, v in dl)
    return head(d, extra) + f'''<a class="skip" href="#main">{d['skip']}</a>
<header class="carousel" role="region" aria-roledescription="carousel" aria-label="{d['ui']['region']}">
<div class="wrap bar"><a class="brand" href="{d['path']}">{MARK}{d['brand']}</a><nav>{nav}<a href="{o}" lang="{olang}" hreflang="{olang}">{oname}</a></nav></div>
{slides}<div class="wrap tabs">{tabs}<button class="pause" type="button" aria-label="{d['ui']['pause']}" data-pause="{d['ui']['pause']}" data-play="{d['ui']['play']}"><svg viewBox="0 0 20 20" aria-hidden="true"><path class="i-pause" d="M5 3h3.5v14H5zM11.5 3H15v14h-3.5z"/><path class="i-play" d="M5 3l12 7-12 7z"/></svg></button></div>
</header>
<main id="main">
<div class="statement"><div class="wrap"><h1>{h1}</h1><p class="lede">{e(d['lede'])}</p></div>
{WAVES}</div>
<section id="services"><div class="wrap"><h2>{d['sh']}</h2><p class="intro">{e(d['si'])}</p><div class="services">
{services}</div></div></section>
<section id="work" class="work"><div class="wrap"><h2>{d['wh']}</h2><p class="intro">{e(d['wi'])}</p><ol class="steps">
{steps}</ol></div></section>
<section><div class="wrap clients"><img src="/assets/img/ferry.webp" width="1600" height="1093" alt="{e(d['alt']['ferry'])}" loading="lazy"><div><h2>{d['ch']}</h2>{"".join(f"<p>{e(p)}</p>" for p in d['cp'])}</div></div></section>
<section id="company" class="company"><div class="wrap"><h2>{d['coh']}</h2><p class="intro">{e(d['coi'])}</p><dl>
{rows}</dl></div></section>
</main>
<footer><div class="wrap"><span>{d['foot']}</span><span>{d['place']}</span></div></footer>
<script src="/assets/hero.js" defer></script>
</body>
</html>
'''

(ROOT / "zh").mkdir(exist_ok=True)
(ROOT / "index.html").write_text(page(EN))
(ROOT / "zh/index.html").write_text(page(ZH))
nf = dict(EN, title="Page not found | Wohan Tech Limited")
(ROOT / "404.html").write_text(head(nf) + f'''<header class="top" style="min-height:100vh"><div class="wrap bar"><a class="brand" href="/">{MARK}Wohan Tech</a></div>
<div class="wrap hero"><h1>This page doesn't exist.</h1><p class="lede"><a href="/">Go to the Wohan Tech home page</a></p></div></header>
</body>
</html>
''')
