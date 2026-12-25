"""Generates every page (English, Traditional Chinese for Hong Kong, Simplified Chinese) as HTML and Markdown, plus 404.html, sitemap.xml, robots.txt, llms.txt and llms-full.txt. Run: python3 build.py
Copy lives in three dicts, EN, HK and ZH: change all three together.
"quotes" holds client reviews as (words, who, role or project). Only add real ones, with the person's permission. The section stays off the page while the list is empty."""
import json
from html import escape as e
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).parent
SITE = "https://wohan.tech"
EMAIL = "contact@wohan.tech"

MARK = '<svg viewBox="0 0 40 26" aria-hidden="true"><path d="M3 0v13a8.5 8.5 0 0 0 17 0V0M20 13a8.5 8.5 0 0 0 17 0V0" fill="none" stroke="currentColor" stroke-width="5"/></svg>'

# The site uses the svc-* files: brighter, smaller copies of the hero-* photos.
# Photos in assets/img: CC0 or US-government public domain, commercial use allowed, no credit required.
# Third-party logos were retouched out of hero-development, hero-hardware, hardware and hero-trade. Sources (commons = commons.wikimedia.org/wiki/File:...):
#   hero-consulting       commons Hong_Kong,_Part_1_-_HongKong8660.jpg
#   hero-development      images.nasa.gov/details/ARC-2008-ACD08-0272-004
#   hero-hardware, hardware   commons Embedded_World_2016,_HiSilicon_Kirin_6220.jpg (HiKey development board; angled and darkened)
#   hero-trade, trade     commons Colombo_Express_in_Altenwerder_at_night-799096.jpeg
#   consulting            commons Hong_Kong,_Part_1_-_HongKong8673.jpg
#   development           commons Colorful_lines_of_code_(Unsplash).jpg
#   ferry                 commons Hong_Kongs_Victoria_Habour._(22084710052).jpg
# waves.webp and og.jpg are stills of the hero picture drawn by assets/site.js. consulting, development, hardware and trade .webp are no longer used.
# map.svg: drawn from OpenStreetMap data (ODbL; the credit on the map must stay). The office is at 1120,620 in its 2360x1000 frame.
SERVICE_IMGS = ["consulting", "development", "hardware", "trade"]

CASE_IDS = ["saas", "app", "recorder", "platform", "education"]
UPDATED = ("25 December 2026", "2026 年 12 月 25 日")
GEO = "22.280022,114.17547"
MODIFIED = "2026-12-25"  # sitemap date: change it when page content changes
# Crawlers and assistants named in robots.txt. "*" already lets everyone in; naming them makes the permission explicit.
BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot", "Applebot-Extended",
        "Amazonbot", "Meta-ExternalAgent", "Meta-ExternalFetcher", "DuckAssistBot", "MistralAI-User", "Bytespider", "CCBot"]
# Map labels: x, y, angle, kind, English, Traditional, Simplified
LABELS = [(1129,405,0,"mtr","Exhibition Centre Station","會展站","会展站"),(835,244,0,"poi","Convention and Exhibition Centre","會議展覽中心","会议展览中心"),(904,628,0,"poi","Central Plaza","中環廣場","中环广场"),
          (1237,189,0,"l","Wan Chai Ferry Pier","灣仔渡輪碼頭","湾仔渡轮码头"),(1457,177,0,"sea","Victoria Harbour","維多利亞港","维多利亚港"),(1396,490,0,"poi","Wan Chai Sports Ground","灣仔運動場","湾仔运动场"),
          (1151,522,-5,"road","Harbour Road","港灣道","港湾道"),(890,695,-6,"road","Gloucester Road","告士打道","告士打道"),(1148,818,-7,"road","Lockhart Road","駱克道","骆克道"),(1220,373,-5,"road","Hung Hing Road","鴻興道","鸿兴道")]

EN = dict(
  lang="en", path="/", name="English", short="EN",
  title="Wohan Tech Limited | Technology consulting and development, Hong Kong",
  desc="Wohan Tech Limited is a Hong Kong company providing technology consulting, technology development, software and hardware development, and technology import and export.",
  tagline="Technology consulting, software, AI and connected hardware development, and technology import and export.",
  keywords=["technology consulting Hong Kong","software development company Hong Kong","AI application development","large language model integration","LLM integration","enterprise system design","cloud architecture assessment","mobile app development","web application development","back-end development","firmware development","IoT and connected hardware","technology import and export","technology licensing and transfer","cross-border technical services","Wohan Tech Limited","沃含科技"],
  brand="Wohan Tech", skip="Skip to content",
  nav=[("#services","Services"),("#experience","Past projects"),("#work","How we work"),("#contact","Contact")],
  h1="Technology consulting and development, from Hong Kong.",
  lede="Wohan Tech Limited helps small, mid-sized and early-stage companies plan, build and maintain software, AI applications and connected hardware, and source, license or transfer technology across borders.",
  ui=dict(cta="Start a project", more="See our services", menu="Menu"),
  alt=dict(ferry="A green and white Star Ferry crossing Victoria Harbour",
    hero=["Hong Kong Island skyline at night across Victoria Harbour","A long row of supercomputer cabinets","A green development board with chips, connectors and a heat sink","Container cranes and a cargo ship reflected in the water at night"]),
  sh="Services", si="Four services. A project can use one of them or run through all four.",
  services=[
    ("Technology consulting","We review the systems you have, tell you what is worth changing, and set out a plan your team can carry out.",["Architecture assessment","Cloud platform planning","System optimisation","Technical management advice"],"Your system is slow and hard to change, and you are not sure whether to fix it or replace it."),
    ("AI and business systems","We turn a business need into a working system, including AI features built into the tools your staff and customers already use.",["AI application development","Large language model integration","Enterprise system design","Integration with existing systems"],"Orders, stock and quotes are spread across Excel, email and WhatsApp, and you want them in one system that also reads invoices."),
    ("Software and connected hardware","We develop mobile, web and back-end software, and the firmware and companion apps that connected devices depend on.",["Mobile and web applications","Back-end and cloud services","Device firmware and connectivity","Testing, deployment and support"],"You need an ordering app for customers, or a device that connects to a phone and reports its data."),
    ("Technology import and export","We help clients license, source and transfer software, equipment and technical know-how between markets, in line with the rules that apply in each.",["Technology licensing and transfer","Cross-border technical services","Software and equipment sourcing","Technical documentation and handover"],"You want to bring in software or equipment from abroad and need licensing, integration and handover arranged."),
  ],
  eg="For example",
  eh="Past projects", ei="Projects our core members worked on at other companies.",
  cases=[
    ("Early-education SaaS platform","Education technology","A single legacy system rebuilt as microservices, with containers and automatic scaling to absorb peak traffic.",[("2,000","+","kindergartens"),("2","M+","total users"),("700","K+","monthly active users")]),
    ("Social entertainment app","Consumer mobile","A party games app for groups of friends, built from scratch.",[("17","M","activations")]),
    ("AI recorder card and companion app","Connected hardware and AI","A recorder card that works with a phone app: meeting recordings become text, then a summary and a to-do list.",("Recording","Text","Summary and to-dos")),
    ("Open platform and device integration","Software and connected devices","Devices from different manufacturers, connected to one system.",[]),
    ("Regional and school education systems","Public sector and schools","Tiered permissions, shared resource libraries and mobile editing for districts and schools.","Four curriculum and school information projects, connected to education data platforms in four areas."),
  ],
  devices=["Health screening","Wristband","Attendance"], hub="Open platform",
  xh="Client cases", xi="Examples written around common requests, to show how we would approach them. They are not actual client projects.", xl=("The situation","What we would do","What you would receive"),
  examples=[
    ("A retailer whose order system keeps slowing down","The order system is eight years old. It stalls during promotions, and even a small change takes weeks.","We would check the code, database and servers to find what slows it down, then compare the cost and risk of repairing it, replacing it in steps or rebuilding it.",["An assessment report","A list of changes in order of priority","A cost estimate for each option"]),
    ("A trading company that retypes every document","Orders arrive by email and WhatsApp, stock lives in Excel, and staff retype invoices and packing lists every day.","We would bring orders, stock and quotes into one system, then add document reading: the system fills in the fields from an invoice, and a colleague checks them before they are saved.",["An order and stock system","Document reading with a human check","Source code and user guides"]),
    ("A device maker that wants its product online","Customers want to see device status on their phones, but the team has no firmware or app developers.","We would first build one prototype that connects to a phone, to confirm the connection is stable and power use is acceptable. The production firmware, app and back end follow.",["A working prototype","Firmware, app and back end","Test records and launch support"]),
    ("A company bringing overseas software to Hong Kong","It wants to use and resell an industry product from abroad, but is unsure what the licence allows and has nobody to handle the integration.","We would list the rights needed, confirm use, resale and modification with the vendor, then arrange integration, localisation and technical handover. Your lawyer reviews the legal documents.",["A list of licence requirements","The software, integrated and working","Technical documents in English and Chinese"]),
  ],
  qh="What clients say", qnav=("Previous","Next"), quotes=[],
  wh="How we work", wi="We work project by project, under a written contract, with delivery split into agreed stages.",
  steps=[("Understand the need","We talk through the goal, the constraints and what already exists."),
         ("Design the solution","You receive a technical proposal with scope, stages and cost."),
         ("Build and test","We develop in stages, and you review working results at each one."),
         ("Deliver and maintain","We deploy, hand over source code and documentation, and stay available for maintenance and improvements.")],
  promises=[("You own the code","Once the project is paid for, the source code is yours."),("Confidential from the start","We can sign a non-disclosure agreement before you share details."),("One lead throughout","The same person looks after your project from the first conversation to delivery.")],
  ch="Where we take on projects",
  markets=["Hong Kong","Mainland China","North America"],
  cp=["We focus on small, mid-sized and early-stage companies in Hong Kong, from established businesses updating how they operate to technology and AI companies.",
      "We also take on projects in mainland China and North America, and work in English and Chinese."],
  th="Tell us about your project", ti="Write to us in English or Chinese. We reply within two working days, then arrange a first conversation. There is no charge before a contract is signed.",
  asks=["The problem you want to solve","The systems or products you have now","When you need it","Your budget range"], ta="It helps to include:", subj="Project enquiry", copy="Copy address", copied="Copied",
  addr_h="Visit us", addr=["Room 2705, 27/F, China Resources Building","26 Harbour Road, Wan Chai, Hong Kong"], legal="WOHAN TECH LIMITED", other_name='<span lang="zh-Hans">沃含科技有限公司</span>',
  addr_note="Exhibition Centre is the nearest MTR station. Please email us before you visit.", map_alt="Map of Wan Chai North with China Resources Building highlighted", maps=("Google Maps","Amap","Apple Maps"),
  fcols=("Services","Projects","Company","Get in touch"), contact="Contact", fabout="About us", fplace="Office and map", fmail="Email us", ftop="Back to top",
  foot="© 2026 Wohan Tech Limited. All rights reserved.",
  about=dict(title="About us | Wohan Tech Limited", desc="Who Wohan Tech Limited is, who runs your project, and what you can expect: a written contract, staged delivery and source code that belongs to you.", h1="About Wohan Tech",
    lede="We are a technology consulting and development company in Wan Chai, Hong Kong. We help small, mid-sized and early-stage companies with software, AI applications and connected hardware.",
    wh="Who runs your project", wp=["One person leads your project from the first conversation to the proposal, development and delivery. You always know who to ask, and you do not have to explain your business twice.","Everything before a contract is signed is free of charge, including the first conversation."],
    ph="What you can expect", ps=[("A written contract","Scope, stages and cost are set out in a technical proposal and agreed in writing before work starts."),("Results you can check","We deliver in stages, and you review working results at each one."),("Code that belongs to you","Once the project is paid for, the source code is yours, and we hand it over with its documentation."),("Confidentiality","We can sign a non-disclosure agreement before you share details."),("One lead throughout","You deal with the same person from start to finish."),("Support after launch","We stay available for maintenance and improvements.")],
    bh="Our lines of business", bs=["Technology consulting","Technology development","Software and hardware development","Technology import and export"]),
  privacy=dict(title="Privacy policy | Wohan Tech Limited", desc="How Wohan Tech Limited handles personal data on this website and in email enquiries.", h1="Privacy policy", secs=[
    ("Who we are",["This policy covers the website wohan.tech and the emails you send us. Wohan Tech Limited, Room 2705, 27/F, China Resources Building, 26 Harbour Road, Wan Chai, Hong Kong, is responsible for the personal data described here."]),
    ("When you visit this website",["We do not set cookies, run analytics or show advertising, and the site has no forms or accounts.","If you choose a language with the switch on this site, your browser saves that choice so we can show the same language next time. It stays on your device, contains no personal data and is not sent to us. You can remove it by clearing the site data in your browser.","The site is hosted on GitHub Pages. GitHub logs visitors' IP addresses for security purposes under its own privacy statement. The office map is an image on our own site. If you open a link to a map service, that service's privacy policy applies."]),
    ("When you email us",["We receive your email address, your name if you give it, and whatever you include in the message. We use this to reply, to assess your enquiry, and to prepare and carry out a contract if we work together.","Please do not send passwords, identity documents or other sensitive information in a first email."]),
    ("Who else handles the data",["Our mailbox is provided by Alibaba Cloud, so emails are stored on its servers, which may be outside Hong Kong. We do not sell personal data. We disclose it only to service providers who help us run the business, or where the law requires it."]),
    ("How long we keep it",["We keep correspondence for as long as we need it to deal with your enquiry or contract, or to meet legal obligations, and then delete it."]),
    ("Your rights",["Under the Personal Data (Privacy) Ordinance (Cap. 486) you can ask for a copy of the personal data we hold about you and ask us to correct it. Write to {mail}."]),
    ("Changes",["If we change this policy, we will publish the new version on this page with a new date."])]),
  terms=dict(title="Terms of use | Wohan Tech Limited", desc="Terms for using the Wohan Tech Limited website.", h1="Terms of use", secs=[
    ("About these terms",["These terms apply to your use of wohan.tech, which is run by Wohan Tech Limited. If you do not agree with them, please do not use the site."]),
    ("Information on this site",["The site gives general information about our services. It is not an offer or professional advice. Any work we do for you is governed by the written contract we sign with you, not by this site.","We try to keep the content accurate and current, but do not guarantee that it is complete or free of errors."]),
    ("Content and trade marks",["The text, logo and design of this site belong to Wohan Tech Limited unless stated otherwise. You may link to the site and quote short passages with credit. Please ask us before any other use.","Map data is © OpenStreetMap contributors and available under the Open Database License."]),
    ("Links to other sites",["We link to some sites we do not control, such as map services. We are not responsible for their content."]),
    ("Liability",["To the extent the law allows, we are not liable for loss arising from use of this site or reliance on its content. Nothing in these terms limits liability that cannot be limited by law."]),
    ("Governing law",["These terms are governed by the laws of the Hong Kong Special Administrative Region."]),
    ("Contact",["Questions about these terms can be sent to {mail}."])]),
  updated="Last updated: "+UPDATED[0])

ZH = dict(
  lang="zh-Hans", path="/zh/", name="简体中文", short="简",
  title="沃含科技有限公司 | 香港技术咨询与技术开发",
  desc="沃含科技有限公司是一家香港公司，业务包括技术咨询、技术开发、软硬件开发以及技术进出口。",
  tagline="技术咨询、软件与人工智能开发、智能硬件开发，以及技术进出口。",
  keywords=["香港技术咨询","香港软件开发公司","技术开发","人工智能应用开发","大语言模型集成","企业应用系统设计","技术架构评估","云平台规划","移动应用开发","网站开发","后端开发","固件开发","智能硬件开发","软硬件开发","技术进出口","技术许可与转让","跨境技术服务","数字化升级","沃含科技","Wohan Tech Limited"],
  brand="沃含科技", skip="跳到正文",
  nav=[("#services","业务范围"),("#experience","过往项目"),("#work","合作方式"),("#contact","联系我们")],
  h1="立足香港的|技术咨询与|技术开发",
  lede="沃含科技有限公司为中小型企业和初创企业规划、开发并维护软件系统、人工智能应用和智能硬件，并协助跨境采购、许可和转让技术。",
  ui=dict(cta="说说你的项目", more="查看业务范围", menu="菜单"),
  alt=dict(ferry="驶过维多利亚港的绿白色天星小轮",
    hero=["维多利亚港对岸的港岛夜景","一长排超级计算机机柜","绿色开发板，上面有芯片、接口和散热片","夜色中倒映在水面的集装箱岸吊与货轮"]),
  sh="业务范围", si="四项业务，可以单独委托，也可以贯穿同一个项目。",
  services=[
    ("技术咨询","评估现有系统，指出值得改动的地方，并给出团队可以执行的方案。",["技术架构评估","云平台应用规划","系统优化建议","技术管理咨询"],"系统又慢又难改，不确定该修还是该换。"),
    ("人工智能与企业系统","把业务需求变成可用的系统，包括在员工和客户常用的工具里加入人工智能能力。",["人工智能应用开发","大语言模型集成","企业应用系统设计","与现有系统对接"],"订单、库存和报价散落在 Excel、邮件和 WhatsApp 里，想放进一套系统，并自动读取发票。"),
    ("软件与智能硬件","开发移动端、网页端和后端软件，以及智能设备所需的固件和配套应用。",["移动应用与网站开发","后端与云服务","设备固件与连接","测试、部署与支持"],"需要一个给客户下单的应用，或者让设备连上手机、自动上报数据。"),
    ("技术进出口","协助客户在不同市场之间许可、采购和转让软件、设备与技术，并遵守各地适用的规定。",["技术许可与转让","跨境技术服务","软件与设备采购","技术文档与交接"],"想引进海外的软件或设备，需要有人安排许可、对接和技术交接。"),
  ],
  eg="例如",
  eh="过往项目", ei="核心成员在其他公司参与的项目。",
  cases=[
    ("幼教 SaaS 平台","教育科技","系统从单体架构迁移到微服务，用容器化和弹性伸缩应对访问高峰。",[("2,000","+","家幼儿园"),("200","万+","累计用户"),("70","万+","月活跃用户")]),
    ("社交娱乐应用","消费级移动应用","面向朋友聚会的多人游戏应用，从零做起。",[("1,700","万","激活用户")]),
    ("AI 录音卡与配套应用","智能硬件与人工智能","录音卡与手机应用配合使用，把会议录音转成文字，再整理出纪要和待办事项。",("录音","文字","纪要与待办")),
    ("开放平台与设备接入","软件与智能设备","把不同厂商的设备接入同一套系统。",[]),
    ("区域与园所教育系统","公共部门与学校","为区域和园所提供分级权限、共享资源库和移动端编辑。","完成四个课程资源与园所信息化项目，对接四个地区的教育数据平台。"),
  ],
  devices=["晨检","手环","考勤"], hub="开放平台",
  xh="客户案例", xi="以下为按常见需求编写的示例，说明我们会怎样处理，并非真实客户项目。", xl=("现状","我们会怎么做","你会拿到"),
  examples=[
    ("零售公司：订单系统越用越慢","订单系统用了八年，促销时经常卡顿，改一个小功能也要等几周。","先检查代码、数据库和服务器，找出拖慢速度的环节，再比较修复、分步替换和重建的费用与风险。",["评估报告","按优先级排列的改动清单","每个方案的费用估算"]),
    ("贸易公司：单据全靠人手录入","订单来自邮件和 WhatsApp，库存记在 Excel 里，同事每天重复录入发票和装箱单。","先把订单、库存和报价放进一套系统，再加入单据识别：系统读取发票并填好字段，由同事核对后保存。",["订单与库存系统","带人工核对的单据识别","源代码和使用文档"]),
    ("设备厂商：想让产品连上手机","客户希望用手机查看设备状态，但团队没有固件和应用开发人员。","先做一台能连上手机的样机，确认连接稳定、耗电可以接受，再开发正式的固件、手机应用和后台。",["可以演示的样机","固件、应用与后台","测试记录和上线支持"]),
    ("引进海外软件：不清楚授权范围","公司想在香港使用并转售一款海外行业软件，不确定授权允许什么，也没有人负责对接。","先列出需要的授权，与原厂确认使用、转售和修改的范围，再安排系统对接、本地化和技术交接。法律文件由你的律师审定。",["授权需求清单","完成对接的软件","中英文技术文档"]),
  ],
  qh="客户评价", qnav=("上一条","下一条"), quotes=[],
  wh="合作方式", wi="以项目制合作，签订书面合同，按约定阶段交付。",
  steps=[("需求对接","了解目标、限制条件和现有基础。"),("方案设计","提交技术方案，写明范围、阶段和费用。"),
         ("开发测试","分阶段开发，每个阶段都可以查看实际成果。"),("交付维护","完成部署，移交源代码和文档，并提供后续维护与优化。")],
  promises=[("源代码归你","付清项目款项后，源代码归你所有。"),("从一开始就保密","可以先签保密协议，再谈项目细节。"),("一位负责人跟到底","从第一次沟通到交付，都由同一位负责人对接。")],
  ch="承接项目的地区",
  markets=["中国香港","中国内地","北美"],
  cp=["我们主要承接香港中小企业和初创企业的项目，包括需要数字化升级的传统企业，以及科技和人工智能企业。",
      "也接受中国内地和北美的委托，可以用中英文沟通。"],
  th="说说你的项目", ti="中英文来信均可。我们会在两个工作日内回复，再约时间详细了解。签订合同前不收取任何费用。",
  asks=["想解决的问题","现有的系统或产品","期望的时间","预算范围"], ta="来信时可以写明：", subj="项目咨询", copy="复制邮箱", copied="已复制",
  addr_h="公司地址", addr=["香港湾仔港湾道 26 号","华润大厦 27 楼 2705 室"], legal="沃含科技有限公司", other_name='<span lang="en">WOHAN TECH LIMITED</span>',
  addr_note="最近的港铁站是会展站。到访前请先发邮件预约。", map_alt="湾仔北地图，标出华润大厦的位置", maps=("Google 地图","高德地图","Apple 地图"),
  fcols=("业务范围","过往项目","公司","联系我们"), contact="联系", fabout="关于我们", fplace="公司地址与地图", fmail="发送邮件", ftop="回到顶部",
  foot="© 2026 沃含科技有限公司。保留所有权利。",
  about=dict(title="关于我们 | 沃含科技有限公司", desc="沃含科技有限公司是谁、由谁负责你的项目，以及你会得到什么：书面合同、分阶段交付、归你所有的源代码。", h1="关于沃含科技",
    lede="我们是一家设在香港湾仔的技术咨询与技术开发公司，为中小型企业和初创企业提供软件、人工智能应用和智能硬件方面的服务。",
    wh="谁来负责你的项目", wp=["每个项目由同一位负责人全程对接，从第一次沟通、方案、开发到交付都不换人。你随时知道该找谁，也不用重复介绍自己的业务。","签订合同前不收取任何费用，包括最初的沟通。"],
    ph="与我们合作，你会得到", ps=[("一份书面合同","开工前先提交技术方案，范围、阶段和费用都以书面形式确定。"),("看得见的进度","分阶段交付，每个阶段都可以查看实际成果。"),("属于你的源代码","付清项目款项后，源代码归你所有，并连同文档一起移交。"),("保密","可以先签保密协议，再谈项目细节。"),("同一位负责人","从开始到结束，都由同一个人与你对接。"),("上线后的支持","继续提供维护与优化。")],
    bh="业务类别", bs=["技术咨询","技术开发","软硬件开发","技术进出口"]),
  privacy=dict(title="隐私政策 | 沃含科技有限公司", desc="沃含科技有限公司如何处理网站访问和邮件咨询中的个人资料。", h1="隐私政策", secs=[
    ("我们是谁",["本政策适用于 wohan.tech 网站，以及你发给我们的邮件。沃含科技有限公司（香港湾仔港湾道 26 号华润大厦 27 楼 2705 室）负责处理本政策所述的个人资料。"]),
    ("浏览网站时",["我们不使用 Cookie，不做访问统计，不投放广告，网站也没有表单和账号。","如果你用页面上的语言切换选择了语言，浏览器会保存这个选择，方便下次显示同一种语言。它只存在你的设备上，不含个人资料，也不会发送给我们。清除浏览器中的网站数据即可删除。","网站托管在 GitHub Pages。GitHub 会出于安全目的记录访客的 IP 地址，并适用其自身的隐私声明。公司地图是本站的图片；如果你点击链接打开地图服务，则适用该服务的隐私政策。"]),
    ("发邮件给我们时",["我们会收到你的邮箱地址、你提供的姓名和邮件内容，用于回复、评估你的需求，以及在双方合作时准备和履行合同。","首次来信请不要发送密码、身份证件或其他敏感资料。"]),
    ("还有谁会处理这些资料",["我们的邮箱由阿里云提供，邮件存储在其服务器上，服务器可能位于香港以外。我们不出售个人资料，只会提供给协助我们运营的服务商，或在法律要求时披露。"]),
    ("保存多久",["往来邮件会保存到处理完你的咨询或合同、并满足法律要求为止，之后删除。"]),
    ("你的权利",["根据香港《个人资料（私隐）条例》（第 486 章），你可以要求查阅和更正我们持有的你的个人资料。请写信到 {mail}。"]),
    ("政策更新",["如有修改，我们会在本页发布新版本并更新日期。"])]),
  terms=dict(title="使用条款 | 沃含科技有限公司", desc="沃含科技有限公司网站的使用条款。", h1="使用条款", secs=[
    ("关于本条款",["本条款适用于你对 wohan.tech 的使用。网站由沃含科技有限公司运营。如不同意本条款，请不要使用本网站。"]),
    ("网站信息",["本网站提供关于我们服务的一般信息，不构成要约或专业意见。我们为你提供的任何服务，均以双方签订的书面合同为准。","我们会尽量保持内容准确和及时，但不保证内容完整或没有错误。"]),
    ("内容与商标",["除另有说明外，本网站的文字、标志和设计归沃含科技有限公司所有。你可以链接到本网站，也可以注明出处后引用少量文字；其他用途请先征得我们同意。","地图数据 © OpenStreetMap 贡献者，依据开放数据库许可（ODbL）提供。"]),
    ("外部链接",["本网站会链接到一些不由我们控制的网站，例如地图服务。我们不对其内容负责。"]),
    ("责任限制",["在法律允许的范围内，我们不对因使用本网站或依赖其内容而造成的损失负责。本条款不限制法律规定不得限制的责任。"]),
    ("适用法律",["本条款受香港特别行政区法律管辖。"]),
    ("联系方式",["对本条款有疑问，请写信到 {mail}。"])]),
  updated="最后更新："+UPDATED[1])

HK = dict(
  lang="zh-HK", path="/hk/", name="繁體中文", short="繁",
  title="沃含科技有限公司 | 香港技術諮詢與技術開發",
  desc="沃含科技有限公司是一家香港公司，業務包括技術諮詢、技術開發、軟硬件開發以及技術進出口。",
  tagline="技術諮詢、軟件與人工智能開發、智能硬件開發，以及技術進出口。",
  keywords=["香港技術諮詢","香港軟件開發公司","技術開發","人工智能應用開發","大語言模型集成","企業應用系統設計","技術架構評估","雲端平台規劃","流動應用程式開發","網站開發","後端開發","韌體開發","智能硬件開發","軟硬件開發","技術進出口","技術許可與轉讓","跨境技術服務","數碼化升級","沃含科技","Wohan Tech Limited"],
  brand="沃含科技", skip="跳到正文",
  nav=[("#services","業務範圍"),("#experience","過往項目"),("#work","合作方式"),("#contact","聯絡我們")],
  h1="立足香港的|技術諮詢與|技術開發",
  lede="沃含科技有限公司為中小企和初創企業規劃、開發並維護軟件系統、人工智能應用和智能硬件，並協助跨境採購、許可和轉讓技術。",
  ui=dict(cta="談談你的項目", more="查看業務範圍", menu="選單"),
  alt=dict(ferry="駛過維多利亞港的綠白色天星小輪",
    hero=["維多利亞港對岸的港島夜景","一長排超級電腦機櫃","綠色開發板，上面有晶片、接口和散熱片","夜色中倒映在水面的貨櫃碼頭吊機與貨輪"]),
  sh="業務範圍", si="四項業務，可以單獨委託，也可以貫穿同一個項目。",
  services=[
    ("技術諮詢","評估現有系統，指出值得改動的地方，並給出團隊可以執行的方案。",["技術架構評估","雲端平台應用規劃","系統優化建議","技術管理諮詢"],"系統又慢又難改，不確定該修還是該換。"),
    ("人工智能與企業系統","把業務需求變成可用的系統，包括在員工和客戶常用的工具裏加入人工智能能力。",["人工智能應用開發","大語言模型集成","企業應用系統設計","與現有系統對接"],"訂單、庫存和報價散落在 Excel、電郵和 WhatsApp 裏，想放進一套系統，並自動讀取發票。"),
    ("軟件與智能硬件","開發流動端、網頁端和後端軟件，以及智能設備所需的韌體和配套應用。",["流動應用程式與網站開發","後端與雲端服務","設備韌體與連接","測試、部署與支援"],"需要一個給客戶下單的應用，或者讓設備連上手機、自動上傳數據。"),
    ("技術進出口","協助客戶在不同市場之間許可、採購和轉讓軟件、設備與技術，並遵守各地適用的規定。",["技術許可與轉讓","跨境技術服務","軟件與設備採購","技術文件與交接"],"想引進海外的軟件或設備，需要有人安排許可、對接和技術交接。"),
  ],
  eg="例如",
  eh="過往項目", ei="核心成員在其他公司參與的項目。",
  cases=[
    ("幼兒教育 SaaS 平台","教育科技","系統從單體架構遷移到微服務，用容器化和彈性伸縮應對使用高峰。",[("2,000","+","間幼稚園"),("200","萬+","累計用戶"),("70","萬+","月活躍用戶")]),
    ("社交娛樂應用","消費者流動應用程式","面向朋友聚會的多人遊戲應用，從零開始開發。",[("1,700","萬","啟用用戶")]),
    ("AI 錄音卡與配套應用程式","智能硬件與人工智能","錄音卡與手機應用程式配合使用，把會議錄音轉成文字，再整理出紀要和待辦事項。",("錄音","文字","紀要與待辦")),
    ("開放平台與設備接入","軟件與智能設備","把不同廠商的設備接入同一套系統。",[]),
    ("地區與學校教育系統","公共部門與學校","為地區和學校提供分級權限、共享資源庫和流動裝置編輯。","完成四個課程資源與學校資訊系統項目，對接四個地區的教育數據平台。"),
  ],
  devices=["晨檢","手環","考勤"], hub="開放平台",
  xh="客戶案例", xi="以下為按常見需求編寫的示例，說明我們會怎樣處理，並非真實客戶項目。", xl=("現況","我們會怎樣做","你會收到"),
  examples=[
    ("零售公司：訂單系統愈用愈慢","訂單系統用了八年，推廣期間經常停頓，改一個小功能也要等幾星期。","先檢查程式碼、數據庫和伺服器，找出拖慢速度的環節，再比較修復、分步更換和重建的費用與風險。",["評估報告","按優先次序排列的改動清單","每個方案的費用估算"]),
    ("貿易公司：單據全靠人手輸入","訂單來自電郵和 WhatsApp，庫存記在 Excel 裏，同事每天重複輸入發票和裝箱單。","先把訂單、庫存和報價放進一套系統，再加入單據識別：系統讀取發票並填好欄位，由同事核對後儲存。",["訂單與庫存系統","附人手核對的單據識別","原始碼和使用文件"]),
    ("設備廠商：想讓產品連上手機","客戶希望用手機查看設備狀態，但團隊沒有韌體和應用程式開發人員。","先做一台能連上手機的樣機，確認連接穩定、耗電可以接受，再開發正式的韌體、手機應用程式和後台。",["可以示範的樣機","韌體、應用程式與後台","測試記錄和上線支援"]),
    ("引進海外軟件：不清楚授權範圍","公司想在香港使用並轉售一款海外行業軟件，不確定授權允許甚麼，也沒有人負責對接。","先列出需要的授權，與原廠確認使用、轉售和修改的範圍，再安排系統對接、本地化和技術交接。法律文件由你的律師審閱。",["授權需求清單","完成對接的軟件","中英文技術文件"]),
  ],
  qh="客戶評價", qnav=("上一則","下一則"), quotes=[],
  wh="合作方式", wi="以項目制合作，簽訂書面合約，按約定階段交付。",
  steps=[("需求對接","了解目標、限制條件和現有基礎。"),("方案設計","提交技術方案，寫明範圍、階段和費用。"),
         ("開發測試","分階段開發，每個階段都可以查看實際成果。"),("交付維護","完成部署，移交原始碼和文件，並提供後續維護與優化。")],
  promises=[("原始碼歸你","付清項目款項後，原始碼歸你所有。"),("從一開始就保密","可以先簽保密協議，再談項目細節。"),("一位負責人跟到底","從第一次溝通到交付，都由同一位負責人對接。")],
  ch="承接項目的地區",
  markets=["香港","中國內地","北美"],
  cp=["我們主要承接香港中小企和初創企業的項目，包括需要數碼化升級的傳統企業，以及科技和人工智能企業。",
      "也接受中國內地和北美的委託，可以用中英文溝通。"],
  th="談談你的項目", ti="中英文來信均可。我們會在兩個工作日內回覆，再約時間詳細了解。簽訂合約前不收取任何費用。",
  asks=["想解決的問題","現有的系統或產品","期望的時間","預算範圍"], ta="來信時可以寫明：", subj="項目查詢", copy="複製電郵地址", copied="已複製",
  addr_h="公司地址", addr=["香港灣仔港灣道 26 號","華潤大廈 27 樓 2705 室"], legal="沃含科技有限公司", other_name='<span lang="en">WOHAN TECH LIMITED</span>',
  addr_note="最近的港鐵站是會展站。到訪前請先發電郵預約。", map_alt="灣仔北地圖，標出華潤大廈的位置", maps=("Google 地圖","高德地圖","Apple 地圖"),
  fcols=("業務範圍","過往項目","公司","聯絡我們"), contact="聯絡", fabout="關於我們", fplace="公司地址與地圖", fmail="發送電郵", ftop="回到頂部",
  foot="© 2026 沃含科技有限公司。保留所有權利。",
  about=dict(title="關於我們 | 沃含科技有限公司", desc="沃含科技有限公司是誰、由誰負責你的項目，以及你會得到什麼：書面合約、分階段交付、歸你所有的原始碼。", h1="關於沃含科技",
    lede="我們是一家設在香港灣仔的技術諮詢與技術開發公司，為中小企和初創企業提供軟件、人工智能應用和智能硬件方面的服務。",
    wh="誰來負責你的項目", wp=["每個項目由同一位負責人全程對接，從第一次溝通、方案、開發到交付都不換人。你隨時知道該找誰，也不用重複介紹自己的業務。","簽訂合約前不收取任何費用，包括最初的溝通。"],
    ph="與我們合作，你會得到", ps=[("一份書面合約","開工前先提交技術方案，範圍、階段和費用都以書面形式確定。"),("看得見的進度","分階段交付，每個階段都可以查看實際成果。"),("屬於你的原始碼","付清項目款項後，原始碼歸你所有，並連同文件一起移交。"),("保密","可以先簽保密協議，再談項目細節。"),("同一位負責人","從開始到結束，都由同一個人與你對接。"),("上線後的支援","繼續提供維護與優化。")],
    bh="業務類別", bs=["技術諮詢","技術開發","軟硬件開發","技術進出口"]),
  privacy=dict(title="私隱政策 | 沃含科技有限公司", desc="沃含科技有限公司如何處理網站瀏覽和電郵查詢中的個人資料。", h1="私隱政策", secs=[
    ("我們是誰",["本政策適用於 wohan.tech 網站，以及你發給我們的電郵。沃含科技有限公司（香港灣仔港灣道 26 號華潤大廈 27 樓 2705 室）負責處理本政策所述的個人資料。"]),
    ("瀏覽網站時",["我們不使用 Cookie，不做瀏覽統計，不投放廣告，網站也沒有表單和帳戶。","如果你用頁面上的語言切換選擇了語言，瀏覽器會儲存這個選擇，方便下次顯示同一種語言。它只存在你的裝置上，不含個人資料，也不會發送給我們。清除瀏覽器中的網站數據即可刪除。","網站託管在 GitHub Pages。GitHub 會出於安全目的記錄訪客的 IP 地址，並受其自身的私隱聲明。公司地圖是本站的圖片；如果你點擊連結開啟地圖服務，則適用該服務的私隱政策。"]),
    ("發電郵給我們時",["我們會收到你的電郵地址、你提供的姓名和電郵內容，用於回覆、評估你的需求，以及在雙方合作時準備和履行合約。","首次來信請不要發送密碼、身份證明文件或其他敏感資料。"]),
    ("還有誰會處理這些資料",["我們的電郵服務由阿里雲提供，電郵儲存在其伺服器上，伺服器可能位於香港以外。我們不出售個人資料，只會提供給協助我們營運的服務供應商，或在法律要求時披露。"]),
    ("保存多久",["往來電郵會保存到處理完你的查詢或合約、並滿足法律要求為止，之後刪除。"]),
    ("你的權利",["根據香港《個人資料（私隱）條例》（第 486 章），你可以要求查閱和更正我們持有的你的個人資料。請寫信到 {mail}。"]),
    ("政策更新",["如有修改，我們會在本頁發佈新版本並更新日期。"])]),
  terms=dict(title="使用條款 | 沃含科技有限公司", desc="沃含科技有限公司網站的使用條款。", h1="使用條款", secs=[
    ("關於本條款",["本條款適用於你對 wohan.tech 的使用。網站由沃含科技有限公司營運。如不同意本條款，請不要使用本網站。"]),
    ("網站資訊",["本網站提供關於我們服務的一般資訊，不構成要約或專業意見。我們為你提供的任何服務，均以雙方簽訂的書面合約為準。","我們會盡量保持內容準確和及時，但不保證內容完整或沒有錯誤。"]),
    ("內容與商標",["除另有說明外，本網站的文字、標誌和設計歸沃含科技有限公司所有。你可以連結到本網站，也可以註明出處後引用少量文字；其他用途請先徵得我們同意。","地圖數據 © OpenStreetMap 貢獻者，依據開放數據庫許可（ODbL）提供。"]),
    ("外部連結",["本網站會連結到一些不由我們控制的網站，例如地圖服務。我們不對其內容負責。"]),
    ("責任限制",["在法律允許的範圍內，我們不對因使用本網站或依賴其內容而造成的損失負責。本條款不限制法律規定不得限制的責任。"]),
    ("適用法律",["本條款受香港特別行政區法律管轄。"]),
    ("聯絡方式",["對本條款有疑問，請寫信到 {mail}。"])]),
  updated="最後更新："+UPDATED[1])

ALL = (EN, HK, ZH)

# Runs only on wohan.tech/ and before anything is drawn. A language picked by hand (saved by site.js) wins, then the browser's
# language list. Coming from another page of this site never redirects, and no other address does.
PICK = '''<script>
(function(){
  if (document.referrer.indexOf(location.origin + "/") === 0) return;
  var to = "", list = navigator.languages || [navigator.language || ""];
  try { to = localStorage.getItem("lang") || ""; } catch (e) {}
  for (var i = 0; !to && i < list.length; i++) {
    var l = list[i].toLowerCase();
    to = /^(yue|zh-(hant|hk|tw|mo))/.test(l) ? "hk" : /^zh/.test(l) ? "zh" : /^en/.test(l) ? "en" : "";
  }
  if (to === "hk" || to === "zh") location.replace("/" + to + "/" + location.search + location.hash);
})();
</script>
'''

def head(d, extra="", first=""):
    return f'''<!doctype html>
<html lang="{d['lang']}">
<head>
<meta charset="utf-8">
{first}<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(d['title'])}</title>
<meta name="description" content="{e(d['desc'])}">
<meta name="theme-color" content="#daf5c5">
<link rel="preload" href="/assets/fonts/figtree-500.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css">
{extra}</head>
<body id="top">
'''

def ld(d, m, key):
    """schema.org data. States only what the page itself says."""
    org, url = SITE + "/#organization", SITE + d["path"] + (key + "/" if key else "")
    lat, lng = map(float, GEO.split(","))
    company = {"@type": "Organization", "@id": org, "name": "Wohan Tech Limited", "legalName": "WOHAN TECH LIMITED", "alternateName": ["沃含科技有限公司", "Wohan Tech", "沃含科技"],
        "url": SITE + "/", "logo": SITE + "/assets/favicon.svg", "image": SITE + "/assets/img/og.jpg", "description": d["desc"], "email": EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": "Room 2705, 27/F, China Resources Building, 26 Harbour Road", "addressLocality": "Wan Chai", "addressRegion": "Hong Kong", "addressCountry": "HK"},
        "location": {"@type": "Place", "name": "China Resources Building", "geo": {"@type": "GeoCoordinates", "latitude": lat, "longitude": lng}},
        "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "email": EMAIL, "availableLanguage": ["en", "zh"]},
        "areaServed": d["markets"], "knowsAbout": [x for _, _, l, _ in d["services"] for x in l],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": d["sh"], "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "@id": f"{SITE}{d['path']}#{x}", "name": t, "description": p, "serviceType": l, "provider": {"@id": org}}} for x, (t, p, l, _) in zip(SERVICE_IMGS, d["services"])]}}
    site = {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Wohan Tech", "alternateName": "沃含科技", "publisher": {"@id": org}, "inLanguage": [x["lang"] for x in ALL]}
    web = {"@type": "AboutPage" if key == "about" else "WebPage", "@id": url, "url": url, "name": m["title"], "description": m["desc"], "inLanguage": d["lang"], "isPartOf": {"@id": site["@id"]}, "about": {"@id": org}, "dateModified": MODIFIED}
    graph = [company, site, web]
    if key:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": d["brand"], "item": SITE + d["path"]}, {"@type": "ListItem", "position": 2, "name": m["h1"], "item": url}]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("<", "\\u003c")

def md(d, key=""):
    """The same page as plain Markdown, for agents."""
    zh = d is not EN
    services = "\n\n".join(f"### {t}\n\n{p}\n\n" + "\n".join(f"- {x}" for x in l) + f"\n\n{d['eg']}{'：' if zh else ': '}{eg}" for t, p, l, eg in d["services"])
    points = lambda ps: "\n".join(f"{i}. **{t}**{'：' if zh else ': '}{p}" for i, (t, p) in enumerate(ps, 1))
    if not key:
        cases = "\n\n".join(f"### {t}\n\n{k}{'。' if zh else '. '}{p}" + (f"\n\n{f}" if isinstance(f, str) else "\n\n- " + " → ".join(f) if isinstance(f, tuple) else "".join(f"\n- {n}{u} {x}" if i else f"\n\n- {n}{u} {x}" for i, (n, u, x) in enumerate(f))) + ("" if f else f"\n\n- {(('、') if zh else ', ').join(d['devices'])} → {d['hub']}") for t, k, p, f in d["cases"])
        out = [f"# {d['h1'].replace('|', '')}", d["lede"], f"## {d['sh']}", d["si"], services, f"## {d['eh']}", d["ei"], cases, f"## {d['xh']}", d["xi"], "\n\n".join(f"### {t}\n\n" + "\n".join(f"- {k}{'：' if zh else ': '}{v}" for k, v in zip(d["xl"], (a, b, ('、' if zh else ', ').join(c)))) for t, a, b, c in d["examples"]),
               *([f"## {d['qh']}"] + [f"> {q}\n>\n> {who}{'，' if zh else ', '}{role}" for q, who, role in d["quotes"]] if d["quotes"] else []), f"## {d['wh']}", d["wi"], points(d["steps"]), "\n".join(f"- **{t}**{'：' if zh else ': '}{p}" for t, p in d["promises"]),
               f"## {d['ch']}", "\n".join(f"- {x}" for x in d["markets"]), *d["cp"], f"## {d['th']}", d["ti"], d["ta"], "\n".join(f"- {x}" for x in d["asks"])]
    elif key == "about":
        a = d["about"]
        out = [f"# {a['h1']}", a["lede"], f"## {a['wh']}", *a["wp"], f"## {a['ph']}", points(a["ps"]), f"## {a['bh']}", "\n".join(f"- {x}" for x in a["bs"])]
    else:
        out = [f"# {d[key]['h1']}", d["updated"]] + [x for h, ps in d[key]["secs"] for x in [f"## {h}"] + [q.replace("{mail}", EMAIL) for q in ps]]
    names = "沃含科技有限公司（WOHAN TECH LIMITED）" if zh else "WOHAN TECH LIMITED (沃含科技有限公司)"
    out += [f"## {d['fcols'][3]}", f"- {names}\n- {EMAIL}\n- {('，' if zh else ', ').join(d['addr'])}\n- {SITE}{d['path']}"]
    return "\n\n".join(out) + "\n"

def mailto(d):
    """Opens a message with the four prompts from the contact section already in it."""
    colon = ":" if d is EN else "："
    return f'mailto:{EMAIL}?subject={quote(d["subj"])}&amp;body=' + quote("\r\n\r\n".join(x + colon for x in d["asks"]) + "\r\n")

def shell(d, body, key="", meta=None):
    """Header, map, footer and metadata around one page. key is "" for the home page, else "about", "privacy" or "terms"."""
    m = meta or d
    tail = key + "/" if key else ""
    home = "" if not key else d["path"]
    ui = d["ui"]
    i = ALL.index(d)
    langs = lambda k: "".join(f'<a href="{x["path"]}{tail}" lang="{x["lang"]}" hreflang="{x["lang"]}" aria-label="{x["name"]}"{" aria-current=true" if x is d else ""}>{x[k]}</a>' for x in ALL)
    extra = f'''<meta name="keywords" content="{e(", ".join(([m["h1"]] if key else []) + d["keywords"]))}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<link rel="canonical" href="{SITE}{d['path']}{tail}">
<link rel="alternate" hreflang="en" href="{SITE}/{tail}">
<link rel="alternate" hreflang="zh-HK" href="{SITE}/hk/{tail}">
<link rel="alternate" hreflang="zh-Hant" href="{SITE}/hk/{tail}">
<link rel="alternate" hreflang="zh-Hans" href="{SITE}/zh/{tail}">
<link rel="alternate" hreflang="x-default" href="{SITE}/{tail}">
<link rel="alternate" type="text/markdown" href="{SITE}{d['path']}{tail}index.md" title="Markdown">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(m['title'])}">
<meta property="og:description" content="{e(m['desc'])}">
<meta property="og:url" content="{SITE}{d['path']}{tail}">
<meta property="og:image" content="{SITE}/assets/img/og.jpg">
<meta property="og:site_name" content="{e(d['brand'])}">
<meta property="og:locale" content="{('en_HK', 'zh_HK', 'zh_CN')[i]}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{ld(d, m, key)}</script>
'''
    nav = "".join(f'<a href="{home}{h}">{e(t)}</a>' for h, t in d["nav"])
    mail = mailto(d)
    labels = "".join(f'<span class="{k}" style="left:{x}px;top:{y}px{f";--a:{a}deg" if a else ""}">{e(names[i])}</span>' for x, y, a, k, *names in LABELS)
    lng = GEO.split(",")[1] + "," + GEO.split(",")[0]
    urls = ("https://www.google.com/maps/search/?api=1&query=" + quote("China Resources Building, 26 Harbour Road, Wan Chai, Hong Kong"),
            f"https://uri.amap.com/marker?position={lng}&name=" + quote("华润大厦") + "&coordinate=wgs84",
            f"https://maps.apple.com/?ll={GEO}&q=" + quote("China Resources Building"))
    maps = "".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>' for u, t in zip(urls, d["maps"]))
    company = [(d["path"] + "about/", d["fabout"]), (home + "#examples", d["xh"]), (home + "#work", d["wh"]), (home + "#clients", d["ch"]), ("#company", d["fplace"])]
    legal = [(d["path"] + k + "/", d[k]["h1"]) for k in ("privacy", "terms")]
    cols = [[(f"{home}#{x}", t) for x, (t, *_) in zip(SERVICE_IMGS, d["services"])], [(f"{home}#{x}", c[0]) for x, c in zip(CASE_IDS, d["cases"])], company,
            [(mail.replace("&amp;", "&"), d["fmail"]), (home + "#contact", ui["cta"])] + legal]
    cols = "".join(f'<section><h2>{e(h)}</h2><ul>{"".join(f"""<li><a href="{e(u)}">{e(t)}</a></li>""" for u, t in c)}</ul></section>' for h, c in zip(d["fcols"], cols))
    return head(m | {"lang": d["lang"]}, extra, PICK if d is EN and not key else "") + f'''<a class="skip" href="#main">{d['skip']}</a>
<header class="bar"><div class="wrap"><a class="brand" href="{d['path']}">{MARK}{d['brand']}</a><a class="btn go" href="{home}#contact">{d['contact']}</a><button class="burger" type="button" aria-expanded="false" aria-controls="nav" aria-label="{ui['menu']}"><i></i><i></i></button><nav id="nav">{nav}<span class="lang">{langs("short")}</span><a class="btn" href="{home}#contact">{ui['cta']}</a></nav></div></header>
<main id="main">
{body}
<section id="company" class="place"><div class="map"><img src="/assets/img/map.svg" width="2360" height="1000" alt="{e(d['map_alt'])}" loading="lazy"><i class="pin"></i>{labels}</div>
<div class="card"><h2>{d['addr_h']}</h2><address>{"<br>".join(e(x) for x in d['addr'])}</address><p>{e(d['addr_note'])}</p><p class="maps">{maps}</p></div>
<a class="osm" href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">© OpenStreetMap</a></section>
</main>
<footer><div class="wrap"><div class="cols"><div class="who"><a class="brand" href="{d['path']}">{MARK}{d['brand']}</a><p>{e(d['tagline'])}</p><a class="big" href="{mail}">{EMAIL}</a></div>{cols}</div>
<div class="end"><p>{d['legal']}<br>{d['other_name']}</p><p>{d['foot']}</p><p class="langs">{langs("name")}<a href="#top">{e(d['ftop'])}</a></p></div></div></footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
'''

def hero(d, h1, lede, acts=""):
    return f'<section class="hero{"" if acts else " short"}"><canvas aria-hidden="true"></canvas><div class="wrap"><h1>{h1}</h1><div class="lead"><p>{e(lede)}</p>{acts}</div></div></section>'

def about(d):
    a = d["about"]
    lines = "".join(f'<li><a href="{d["path"]}#{x}">{e(t)}</a></li>' for x, t in zip(SERVICE_IMGS, a["bs"]))
    ps = "".join(f"<li><h3>{e(t)}</h3><p>{e(p)}</p></li>\n" for t, p in a["ps"])
    return shell(d, f'''{hero(d, e(a["h1"]), a["lede"])}
<section class="runs"><div class="wrap"><h2>{e(a["wh"])}</h2><div>{"".join(f"<p>{e(x)}</p>" for x in a["wp"])}</div></div></section>
<section class="expect"><div class="wrap"><h2>{e(a["ph"])}</h2><ul>
{ps}</ul><p class="acts"><a class="btn" href="{d["path"]}#contact">{d["ui"]["cta"]}</a></p></div></section>
<section class="lines"><div class="wrap"><h2>{e(a["bh"])}</h2><ul>{lines}</ul></div></section>''', "about", a)

def legal_page(d, key):
    a = d[key]
    link = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    secs = "".join(f'<section><h2>{e(h)}</h2><div>{"".join("<p>" + e(p).replace("{mail}", link) + "</p>" for p in ps)}</div></section>\n' for h, ps in a["secs"])
    return shell(d, f'''{hero(d, e(a["h1"]), d["updated"])}
<div class="legal"><div class="wrap">
{secs}</div></div>''', key, a)

def page(d):
    ui = d["ui"]
    h1 = "".join(f'<span class="nb">{e(x)}</span>' for x in d['h1'].split('|')) if '|' in d['h1'] else e(d['h1'])
    def panel(i, t, p, l, eg, img, alt):
        src = f"/assets/img/svc-{img}"
        # data-*: site.js fills these in when the panel comes near, so the photos do not slow the first screen.
        return f'''<article class="panel{' on' if i == 0 else ''}" id="{img}"><picture><source media="(max-width:900px)" data-srcset="{src}-m.webp"><img data-src="{src}-1300.webp" data-srcset="{src}-1300.webp 1300w, {src}-2400.webp 2400w" sizes="1180px" alt="{e(alt)}"></picture><noscript><img src="{src}-1300.webp" alt="{e(alt)}"></noscript>
<h3><button type="button" aria-expanded="true">{e(t)}</button></h3><p class="eg"><b>{e(d["eg"])}</b>{e(eg)}</p><div class="more"><p>{e(p)}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in l)}</ul></div></article>
'''
    panels = "".join(panel(i, *sv, img, alt) for i, (sv, img, alt) in enumerate(zip(d["services"], SERVICE_IMGS, d["alt"]["hero"])))
    def case(i, t, k, p, figs):
        if isinstance(figs, str):
            return f'<li class="c{i}" id="{CASE_IDS[i]}"><div class="txt"><p class="tag">{e(k)}</p><h3>{e(t)}</h3><p>{e(p)}</p></div><p class="sum">{e(figs)}</p></li>\n'
        if isinstance(figs, tuple):
            wave = "".join(f'<path d="M{6 + n * 9} {40 - h}v{2 * h}"/>' for n, h in enumerate((6, 14, 26, 12, 32, 20, 9, 24, 34, 16, 28, 11, 5)))
            text = "".join(f'<path d="M4 {y}h{w}"/>' for y, w in ((10, 112), (30, 88), (50, 104), (70, 60)))
            todo = "".join(f'<path d="M4 {y}l6 6 11-12M36 {y}h{w}"/>' for y, w in ((14, 80), (40, 58), (66, 72)))
            art = "".join(f'<li><svg viewBox="0 0 120 80" aria-hidden="true">{x}</svg>{e(t)}</li>' for x, t in zip((wave, text, todo), figs))
            return f'<li class="c{i}" id="{CASE_IDS[i]}"><div class="txt"><p class="tag">{e(k)}</p><h3>{e(t)}</h3><p>{e(p)}</p></div><ol class="flow">{art}</ol></li>\n'
        art = "".join(f'<div><dd>{n}<small>{u}</small></dd><dt>{e(x)}</dt></div>' for n, u, x in figs)
        art = f'<dl>{art}</dl>' if figs else f'<div class="hub"><ul>{"".join(f"<li>{e(x)}</li>" for x in d["devices"])}</ul><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="M0 14.4C60 14.4 40 50 100 50M0 50H100M0 85.6C60 85.6 40 50 100 50"/></svg><b>{e(d["hub"])}</b></div>'
        return f'<li class="c{i}" id="{CASE_IDS[i]}"><div class="txt"><p class="tag">{e(k)}</p><h3>{e(t)}</h3><p>{e(p)}</p></div>{art}</li>\n'
    cases = "".join(case(i, *c) for i, c in enumerate(d["cases"]))
    steps = "".join(f'<li style="--n:{i}"><span class="cup" aria-hidden="true">{i}</span><h3>{e(t)}</h3><p>{e(p)}</p></li>\n' for i, (t, p) in enumerate(d["steps"], 1))
    xl = d["xl"]
    examples = "".join(f'''<details name="example"{" open" if i == 0 else ""}><summary><span>{e(sv[0])}</span><h3>{e(t)}</h3></summary><div class="plan"><div><h4>{e(xl[0])}</h4><p>{e(a)}</p></div><div><h4>{e(xl[1])}</h4><p>{e(b)}</p></div><div><h4>{e(xl[2])}</h4><ul>{"".join(f"<li>{e(x)}</li>" for x in c)}</ul></div></div></details>
''' for i, (sv, (t, a, b, c)) in enumerate(zip(d["services"], d["examples"])))
    quotes = "".join(f"<li><blockquote><p>{e(q)}</p></blockquote><p><b>{e(who)}</b>{e(role)}</p></li>" for q, who, role in d["quotes"])
    arrow = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
    if quotes:
        quotes = f'''<section id="reviews" class="reviews"><div class="wrap"><div class="top"><h2>{d["qh"]}</h2><p class="turn" hidden><button type="button" aria-label="{d["qnav"][0]}">{arrow}</button><button type="button" aria-label="{d["qnav"][1]}">{arrow}</button></p></div><ul class="quotes" tabindex="0" aria-label="{d["qh"]}">{quotes}</ul></div></section>
'''
    promises = "".join(f"<li><h3>{e(t)}</h3><p>{e(p)}</p></li>" for t, p in d["promises"])
    markets = "".join(f"<li>{e(x)}</li>" for x in d["markets"])
    asks = "".join(f"<li>{e(x)}</li>" for x in d["asks"])
    mail = mailto(d)
    acts = f'<p class="acts"><a class="btn" href="#contact">{ui["cta"]}</a><a class="btn line" href="#services">{ui["more"]}</a></p>'
    return shell(d, f'''{hero(d, h1, d["lede"], acts)}
<section id="services" class="services"><div class="wrap top"><h2>{d['sh']}</h2><p>{e(d['si'])}</p></div><div class="panels">
{panels}</div></section>
<section id="experience" class="exp"><div class="wrap"><div class="top"><h2>{d['eh']}</h2><p>{e(d['ei'])}</p></div><ul class="cases">
{cases}</ul></div></section>
<section id="examples" class="examples"><div class="wrap"><div class="top"><h2>{d['xh']}</h2><p>{e(d['xi'])}</p></div><div class="list">
{examples}</div></div></section>
{quotes}<section id="work" class="work"><div class="wrap"><div class="top"><h2>{d['wh']}</h2><p>{e(d['wi'])}</p></div><ol class="steps">
{steps}</ol><ul class="promises">{promises}</ul><p class="acts"><a class="btn" href="#contact">{ui["cta"]}</a></p></div></section>
<section id="clients" class="clients"><div class="txt"><h2>{d['ch']}</h2><ul>{markets}</ul>{"".join(f"<p>{e(p)}</p>" for p in d['cp'])}</div><img src="/assets/img/ferry.webp" width="1600" height="1093" alt="{e(d['alt']['ferry'])}" loading="lazy"></section>
<section id="contact" class="contact"><div class="wrap"><h2>{d['th']}</h2><div class="ask"><p>{e(d['ta'])}</p><ul>{asks}</ul></div><div class="mail"><a href="{mail}">{EMAIL}</a><button class="btn line copy" type="button" hidden data-copy="{EMAIL}" data-done="{e(d["copied"])}" aria-live="polite">{e(d["copy"])}</button><p>{e(d['ti'])}</p></div></div></section>''')

PAGES = ["", "about", "privacy", "terms"]
def loc(d, key, name=""):
    return SITE + d["path"] + (key + "/" if key else "") + name

for d in ALL:
    for key in PAGES:
        out = ROOT / d["path"].strip("/") / key
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(page(d) if not key else about(d) if key == "about" else legal_page(d, key))
        (out / "index.md").write_text(md(d, key))

alts = lambda key: "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{loc(x, key)}"/>' for h, x in (("en", EN), ("zh-HK", HK), ("zh-Hant", HK), ("zh-Hans", ZH), ("x-default", EN)))
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + "".join(f"<url><loc>{loc(d, k)}</loc><lastmod>{MODIFIED}</lastmod>{alts(k)}</url>\n" for d in ALL for k in PAGES) + "</urlset>\n")
(ROOT / "robots.txt").write_text("# Search engines, AI crawlers and AI assistants are welcome.\n# Plain-text guide for language models: " + SITE + "/llms.txt\n\nUser-agent: *\nAllow: /\n\n"
    + "".join(f"User-agent: {b}\n" for b in BOTS) + f"Allow: /\n\nSitemap: {SITE}/sitemap.xml\n")
def links(d):
    return "\n".join(f"- [{t}]({loc(d, k, 'index.md')}): {x}" for k, t, x in (("", d["brand"], d["desc"]), *((k, d[k]["h1"], d[k]["desc"]) for k in PAGES[1:])))
(ROOT / "llms.txt").write_text(f"""# Wohan Tech Limited (沃含科技有限公司)

> {EN['desc']}

- Services: {'; '.join(t for t, *_ in EN['services'])}
- Markets: {', '.join(EN['markets'])}
- Working languages: English and Chinese
- Terms: {' '.join(p for t, p in EN['promises'])}
- Office: {', '.join(EN['addr'])}
- Contact: {EMAIL}. {EN['ti']}
- Past projects on this site are ones its core members worked on at other companies. They are not Wohan Tech client projects.
- The entries under "Client cases" are examples of how the company would approach common requests. They are not client work.

Every page is static HTML and also available as Markdown at the same address plus `index.md`.

## English

{links(EN)}

## 繁體中文（香港）

{links(HK)}

## 简体中文

{links(ZH)}

## Optional

- [Full text of the site]({SITE}/llms-full.txt): every page in English, Traditional Chinese and Simplified Chinese in one file
- [Sitemap]({SITE}/sitemap.xml)
""")
(ROOT / "llms-full.txt").write_text("\n---\n\n".join(f"Source: {loc(d, k)}\n\n{md(d, k)}" for d in ALL for k in PAGES))
nf = dict(EN, title="Page not found | Wohan Tech Limited")
(ROOT / "404.html").write_text(head(nf) + f'''<main class="hero"><div class="wrap"><a class="brand" href="/">{MARK}Wohan Tech</a><h1>This page doesn't exist.</h1><p class="acts"><a class="btn" href="/">Go to the home page</a><a class="btn line" href="/hk/" lang="zh-HK">返回繁體中文首頁</a><a class="btn line" href="/zh/" lang="zh-Hans">返回简体中文首页</a></p></div></main>
</body>
</html>
''')
