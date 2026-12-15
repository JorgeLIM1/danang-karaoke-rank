#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""다낭 가라오케 보조 키워드 허브 페이지 6개 생성기 — build.py 다음에 실행"""
import os, json
from urllib.parse import quote

ROOT = os.path.dirname(os.path.abspath(__file__))
DOMAIN = "https://danangvipktv.com"
KOR = {
    "benz": "벤츠-가라오케", "junko": "준코-가라오케", "eden": "에덴-가라오케",
    "audi": "아우디-가라오케", "uptown": "업타운-가라오케", "the9": "더나인-가라오케",
    "wonopera": "원오페라-가라오케", "bmw": "bmw-가라오케",
}
CSS = """
:root{--gold:#e8b339;--gold2:#f5d576;--dark:#0b0d14;--card:#161a28;--card2:#1d2334;--line:#2b3149;--text:#eef0f8;--sub:#9aa4c4}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:"Apple SD Gothic Neo","Noto Sans KR","Malgun Gothic",-apple-system,sans-serif;background:var(--dark);color:var(--text);line-height:1.8;font-size:16px}
.wrap{max-width:880px;margin:0 auto;padding:0 20px 110px}
nav.crumb{padding:16px 20px;font-size:.88rem;color:var(--sub);max-width:880px;margin:0 auto}
nav.crumb a{color:var(--gold);text-decoration:none;font-weight:600}
header.hhero{background:radial-gradient(120% 120% at 50% 0%,#2a1a4e 0%,#151029 45%,#0b0d14 100%);padding:48px 20px 36px;text-align:center;border-bottom:1px solid var(--line)}
header.hhero .badge{display:inline-block;background:linear-gradient(135deg,var(--gold),var(--gold2));color:#191200;font-weight:800;padding:5px 16px;border-radius:999px;font-size:.86rem;margin-bottom:12px}
header.hhero h1{font-size:clamp(1.5rem,5vw,2.2rem);letter-spacing:-.5px;line-height:1.35}
header.hhero p{color:var(--sub);margin-top:10px;font-size:.95rem;word-break:keep-all}
.gal{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;max-width:880px;margin:18px auto 0;padding:0 20px}
.gal img{width:100%;height:120px;object-fit:cover;border-radius:10px;border:1px solid var(--line)}
@media(max-width:600px){.gal{grid-template-columns:repeat(2,1fr)}.gal img{height:100px}}
main{padding-top:8px}
article p{margin:14px 0;word-break:keep-all}
article h2{color:var(--gold);font-size:1.18rem;margin:34px 0 6px;letter-spacing:-.3px}
article h3{color:var(--gold2);font-size:1.02rem;margin:20px 0 4px}
article ul{padding-left:20px;margin:8px 0}
article li{margin:6px 0}
table.pr{width:100%;border-collapse:collapse;margin:12px 0;font-size:.93rem}
table.pr th,table.pr td{border:1px solid var(--line);padding:9px 12px;text-align:left}
table.pr th{background:#20263e;color:var(--sub)}
.kbox{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--gold);border-radius:14px;padding:18px 20px;margin:18px 0}
.kbox b{color:var(--gold)}
.faq{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:6px 20px;margin:18px 0}
.faq details{border-bottom:1px dashed var(--line);padding:14px 0}
.faq details:last-child{border-bottom:none}
.faq summary{cursor:pointer;font-weight:700;font-size:.97rem;list-style:none}
.faq summary::-webkit-details-marker{display:none}
.faq summary::before{content:"Q. ";color:var(--gold)}
.faq details p{margin:8px 0 4px;font-size:.93rem;color:#cdd4ea}
.faq details[open] p{color:var(--text)}
.cta{position:fixed;bottom:0;left:0;right:0;z-index:30;background:rgba(13,16,26,.94);backdrop-filter:blur(10px);border-top:1px solid var(--line);padding:12px 16px calc(12px + env(safe-area-inset-bottom));display:flex;gap:10px;justify-content:center}
.cta a{flex:1;max-width:320px;text-align:center;text-decoration:none;font-weight:800;padding:13px 20px;border-radius:12px}
.kakao{background:#fee500;color:#191600}.tg{background:linear-gradient(135deg,#2aabee,#229ed9);color:#fff}
footer{color:var(--sub);text-align:center;padding:40px 20px;font-size:.82rem;border-top:1px solid var(--line);margin-top:40px;padding-bottom:calc(60px + env(safe-area-inset-bottom))}
"""

def stars(r):
    full = int(r)
    half = "½" if r - full >= 0.3 else ""
    return "★"*full + half

def gal(keys):
    imgs = []
    for k in keys:
        f = os.path.join(ROOT, "img", f"{k}_1.jpg")
        if os.path.exists(f):
            imgs.append(f'<img src="../img/{k}_1.jpg" alt="다낭 가라오케 사진" loading="lazy" decoding="async">')
    return '<div class="gal">' + "\n".join(imgs[:4]) + '</div>'

def detail_links(exclude=None):
    out = []
    for p in DETAIL:
        if exclude and p["key"] == exclude: return out
        out.append(f'<a href="../{quote(KOR[p["key"]])}/" style="color:var(--gold)">{p["name"]}</a>')
    return out

# 매장 데이터 요약 (build.py와 동기화)
DETAIL = [
 {"key":"benz","rank":1,"name":"벤츠 가라오케","rating":4.9,"reviews":264,"price":"$45~75","tag":"한국인 사장 직영 · 예약제"},
 {"key":"junko","rank":2,"name":"준코 가라오케","rating":4.5,"reviews":409,"price":"$40~65","tag":"여성 오너 · 정찰제"},
 {"key":"eden","rank":3,"name":"에덴 가라오케","rating":4.9,"reviews":696,"price":"$40~60","tag":"24시간 · 한국어 시스템"},
 {"key":"audi","rank":4,"name":"아우디 가라오케","rating":4.5,"reviews":243,"price":"$40~60","tag":"최대 21룸 · 강변"},
 {"key":"uptown","rank":5,"name":"업타운 가라오케","rating":4.8,"reviews":394,"price":"$35~60","tag":"24시간 · 최신 기계"},
 {"key":"the9","rank":6,"name":"더나인 가라오케","rating":4.8,"reviews":144,"price":"$40~60","tag":"2026 신규 오픈"},
 {"key":"wonopera","rank":7,"name":"원오페라 가라오케","rating":5.0,"reviews":39,"price":"$60~90","tag":"구글 5.0 만점"},
 {"key":"bmw","rank":8,"name":"BMW 가라오케","rating":4.6,"reviews":243,"price":"$40~65","tag":"한국인 지분 100%"},
]

def rank_table():
    rows = []
    for p in DETAIL:
        rows.append(f'<tr><td><a href="../{quote(KOR[p["key"]])}/" style="color:var(--gold);font-weight:700;text-decoration:none">{p["name"]}</a></td>'
                    f'<td>{p["rating"]} ({p["reviews"]:,}개)</td><td>{p["price"]}</td><td>{p["tag"]}</td></tr>')
    return ('<table class="pr"><tr><th>매장</th><th>구글 평점(후기)</th><th>1인 평균가</th><th>특징</th></tr>'
            + "\n".join(rows) + '</table>')

def faq_html(items):
    qs = []
    for q, a in items:
        qs.append(f'<details><summary>{q}</summary><p>{a}</p></details>')
    return '<div class="faq">' + "\n".join(qs) + '</div>'

def page(kor_dir, title, desc, badge, h1_sub, body_html, faqs, gal_keys):
    url = f"{DOMAIN}/{quote(kor_dir)}/"
    faq_schema = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}
    bc_schema = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"다낭 가라오케","item":DOMAIN+"/"},
        {"@type":"ListItem","position":2,"name":title.split("|")[0].strip(),"item":url}]}
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="theme-color" content="#0b0d14">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="../img/benz_1.jpg">
<meta property="og:type" content="article">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="icon" type="image/png" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="shortcut icon" href="/favicon.ico">
<link rel="canonical" href="{url}">
<script type="application/ld+json">{json.dumps(faq_schema, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(bc_schema, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<nav class="crumb"><a href="../">다낭 가라오케 TOP8 랭킹</a> › {title.split("|")[0].strip()}</nav>
<header class="hhero">
  <span class="badge">{badge}</span>
  <h1>{h1_sub}</h1>
</header>
{gal(gal_keys)}
<main class="wrap"><article>
{body_html}
{faq_html(faqs)}
<section class="kbox"><b>📌 전체 랭킹 & 예약</b><br>매장 상세 정보와 실시간 가격은 <a href="../" style="color:var(--gold)">다낭 가라오케 TOP8 랭킹</a>에서 확인하세요. 예약은 카카오톡 오픈채팅 또는 텔레그램(@VILLAYOGI) 한통이면 끝 — 날짜·인원만 보내주시면 됩니다.</section>
</article></main>
<div class="cta"><a class="kakao" href="https://qr.kakao.com/talk/5SsC_UYoEzjwfa5_zrsySRfTflE-">카카오톡 예약</a><a class="tg" href="https://t.me/VILLAYOGI">텔레그램 예약</a></div>
<footer>© 2026 다낭 가라오케 랭킹 · 예약: 카카오톡 오픈채팅 / 텔레그램 @VILLAYOGI</footer>
</body>
</html>'''

PAGES = []

# ───────────────────────── 1. 가격 ─────────────────────────
PAGES.append(("다낭-가라오케-가격", 
"다낭 가라오케 가격 완전 정리 | 매장별 비용 비교 (2026)",
"다낭 가라오케 가격은 스몰룸 기준 1인 35~50달러, 미디엄 45~65달러, VIP룸 60~90달러 선입니다. 벤츠·준코·에덴 등 한인 가라오케 8곳의 2026년 매장별 가격대를 비교해 드립니다.",
"2026년 12월 기준","다낭 가라오케 가격","2026년 기준",
"""
<p>다낭 가라오케 가격은 보통 <b>룸 등급과 인원, 세트 구성</b에 따라 달라집니다. 2026년 12월 한인 가라오케 8곳을 직접 조사한 결과, 1인 기준 보편적인 가격대는 다음과 같습니다.</p>
<table class="pr"><tr><th>룸 구분</th><th>1인 가격</th><th>포함 내용</th></tr>
<tr><td>스몰룸</td><td>$35~50</td><td>2~4인 · 기본 세트 (프루트+맥주)</td></tr>
<tr><td>미디엄</td><td>$45~65</td><td>4~8인 · 세트 확대</td></tr>
<tr><td>VIP룸</td><td>$60~90</td><td>프리미엄 · 대형 룸</td></tr></table>
<h2>매장별 1인 평균 가격 비교</h2>
""" + rank_table() + """
<h2>가격을 아끼는 현실적인 팁</h2>
<ul>
<li>대부분의 매장이 <b>정찰제</b>라 호가의 여지는 없습니다. 오히려 눈탱이당할 위험이 없다는 게 한인 가라오케의 장점입니다.</li>
<li>인원이 많을수록 1인 단가가 내려갑니다. 4인 이상이 확정되면 미디엄 세트가성비가 높아집니다.</li>
<li>평일·낮 시간대(24시간 매장 기준)가 한산해 룸 확보가쉬운하고, 심야 피크 시간대는 예약제가 안전합니다.</li>
</ul>
<div class="kbox"><b>💰 정확한 1인 가격은?</b><br>매장·룸·인원에 따라 달라지므로, 인원만 알려주시면 가장 매칭 잘 되는 매장으로 견적까지 받아서 알려드립니다. (카카오톡 오픈채팅)</div>
""",
[("다낭 가라오케 한 팀(4~6인) 비용은 어느 정도인가요?",
  "보통 미디엄 세트 기준 1인 45~65달러선이라 4~6인이면 전체 200~350달러 수준입니다. 매장에 따라 세트 구성이 다르니 정확한 건 예약 시 확인하시는 게 좋습니다."),
 ("다낭 가라오케에서 추가 비용이 있나요?",
  "대부분 정찰제라 추가 요금 없이 세트 구성이 명확합니다. 다만 VIP룸 upgrades나 프리미엄 주류는 별도일 수 있습니다."),
 ("가장 가성비 좋은 다낭 가라오케는 어디인가요?",
  "가격 대비 규모·서비스를 보면 아우디(최대 21룸)와 에덴(24시간·한국어 시스템)이 무난하고,품질 우선이면 Benz·Won Opera 편입니다.")],
["benz","junko","eden","audi"]))

# ───────────────────────── 2. 한인 가라오케 ─────────────────────────
PAGES.append(("다낭-한인-가라오케",
"다낭 한인 가라오케 추천 | 한국인 사장 매장 모음 (2026)",
"다낭 한인 가라오케 대표 매장은 벤츠(한국인 사장 직영), BMW(한국인 지분 100%), 준코(여성 오너)입니다. 한국어 서비스·정찰제·한인 단골 매장만 추려 비교해 드립니다.",
"한국어 풀서비스","다낭 한인 가라오케 추천","한국인 사장 매장만",
"""
<p>다낭 가라오케 중에서도 <b>한국인이 자주 운영하고 한국인 단골이 많은 곳</b>이 별도로 있습니다. 한국어 응대가 되고, 정찰제라 가격 투명하며, 한팀 단위로 가면 응대가 안정적이죠. 2026년 기준대표적 있는 한인 가라오케를 추렸습니다.</p>
<h2>한국인 사장/지분 매장</h2>
""" + rank_table() + """
<h2>한인 가라오케를 고를 때 보는 포인트</h2>
<ul>
<li><b>정찰제 여부</b> — 한인 매장은 대부분 정찰제라 바가지 걱정이 없습니다.</li>
<li><b>한국어 지원</b> — 사장님이 한국인이면 응대와 초이스의사소통이 편합니다.</li>
<li><b>출근 인원</b> — 피크 시간에도 바로 초이스가 되는지 확인하는 게 좋습니다.</li>
</ul>
<div class="kbox"><b>🇰🇷 사장님이 직접 운영</b><br>벤츠·BMW는 한국인 사장님/지분 100%로 운영되며 예약 시 시간 딱 맞춰 초이스가 들어갑니다. 원하는 조건(인원·시간·매장)을 알려주시면 맞춤으로 안내해 드립니다.</div>
""",
[("다낭 한인 가라오케 중 가장 유명한 곳은어디?",
  "한국인 사장 직영으로 유명한 곳은 벤츠 가라오케(팜반동 한인촌)이고, 한국인 지분 100%인 곳은 BMW 가라오케입니다. 둘 다 정찰제에 한국어 응대가 됩니다."),
 ("다낭 한인 가라오케 가격은 비싼가요?",
  "정찰제라 합리적입니다. 1인 35~90달러 선이며 매장·룸 등급에 따라 달라집니다. 한인 매장은 추가 요금이 없어 투명합니다."),
 ("한인 가라오케를 가려면 예약해야 하나요?",
  "네, 피크 시간대에는 예약을 권장합니다. 예약 시 시간 딱 맞춰 초이스가 들어가기 때문입니다.")],
["benz","bmw","junko","eden"]))

# ───────────────────────── 3. 예약 ─────────────────────────
PAGES.append(("다낭-가라오케-예약",
"다낭 가라오케 예약 방법 | 카카오톡·텔레그램 한방 예약 (2026)",
"다낭 가라오케 예약은 카카오톡 오픈채팅 또는 텔레그램(@VILLAYOGI)으로 날짜·인원·매장을 보내주시면 끝. 예약금 없이 정찰제로, 초이스·픽업까지 한 번에 처리해 드립니다.",
"예약금 없음 · 정찰제","다낭 가라오케 예약","한 통으로 끝",
"""
<p>다낭 가라오케 예약은 복잡할 것이 없습니다. <b>날짜·인원·희망 매장</b>만 보내주시면 매칭부터 초이스까지 한 사람(카카오톡 오픈채팅)이 전부 받아 처리해 드립니다.</p>
<h2>예약 절차 — 딱 3단계</h2>
<ul>
<li><b>① 조건 전달</b> — 카카오톡 오픈채팅 또는 Telegram(@VILLAYOGI)으로 날짜·인원·매장을 보냅니다.</li>
<li><b>② 매칭·확정</b> — 보낸 조건에 맞는 매장을 추천받고, 원하시면 바로 확정합니다.</li>
<li><b>③ 방문</b> — 정한 시간에 방문하면 초이스가 이미 세팅되어 있습니다. 예약금은 없습니다.</li>
</ul>
<h2>예약할 때 알면 좋은 것</h2>
<ul>
<li>대부분의 매장이 <b>피크 시간대(저녁 7시 이후)에 예약 권장</b>입니다. 특히 한팀(4인 이상) 단위 방문.</li>
<li>24시간 영업 매장(에덴·업타운·아우디·BMW 등)은 낮 시간에도 이용 가능합니다.</li>
<li>정찰제라 인원·세트만 정해지면 가격은 명확합니다.</li>
</ul>
<h2>매장별 예약 특징</h2>
""" + rank_table() + """
<div class="kbox"><b>📲 지금 예약하기</b><br>아래 카카오톡 버튼 또는 텔레그램으로 "날짜/인원/매장"만 보내주세요. 가장 매칭 잘 되는 곳으로 바로 안내해 드립니다.</div>
""",
[("다낭 가라오케 예약은 어떻게 하나요?",
  "카카오톡 오픈채팅 또는  텔레그램(@VILLAYOGI)으로 날짜·인원·매장을 보내주시면 됩니다. 예약 없이도 가능하지만, 피크 시간대에는 미리 보내시는 게 좋습니다."),
 ("예약금이 있나요?",
  "아니요, 예약금은 없습니다. 정찰제라 매장에서 바로 결제합니다. 인원·세트만 정해지면 가격이 명확합니다."),
 ("픽업도 가능한가요?",
  "매장·일정에 따라 픽업이 가능한 경우가 있으니, 카카오톡으로 숙소 위치와 함께 문의해 주시면 확인해서 알려드립니다.")],
["benz","junko","eden","wonopera"]))

# ───────────────────────── 4. 초이스 ─────────────────────────
PAGES.append(("다낭-가라오케-초이스",
"다낭 가라오케 초이스 잘 고르는 법 | 매장별 특징 (2026)",
"다낭 가라오케 초이스는 매장 스타일과 출근 인원에 따라 달라집니다.서비스 품질가 높은 원오페라, 규모가 큰 아우디, 한국어 시스템의 에덴 등 매장별 초이스 특징을 정리했습니다.",
"초이스 전략","다낭 가라오케 초이스","매장별 초이스 특징",
"""
<p>다낭 가라오케에서 <b>초이스(아가씨 매칭)</b>는 방문의 만족도를 좌우합니다. 초이스는 매장마다 성격이 다르기 때문에, 본인의 스타일에 맞는 매장을 고르는 게 핵심입니다.</p>
<h2>매장별 초이스 특징</h2>
""" + rank_table() + """
<h2>초이스를 잘 고르는 팁</h2>
<ul>
<li><b>서비스 품질 최우선</b>이면 원오페라(구글 5.0, 부티크 스타일)가 좋습니다.</li>
<li><b>한팀 단위로,number가 많으면</b> 아우디(최대 21룸)나 에덴(24시간)이 유리합니다.</li>
<li><b>한국어의사소통·정찰제</b>를 원하면 벤츠·BMW(한국인 사장/지분)가 편합니다.</li>
<li>피크 시간에는 예약제 매장이 대기 없이 바로 초이스가 됩니다.</li>
</ul>
<div class="kbox"><b>🎯 맞춤 초이스 추천</b><br>"몇 분 / 어떤 분위기"만 알려주시면, 그 조건에 가장 잘 맞는 매장과 초이스 스타일을 추천해 드립니다.</div>
""",
[("다낭 가라오케 초이스는 어떻게 고르나요?",
  "매장 스타성에 맞춰 고르시면 됩니다.서비스 품질우선なら 원오페라, 인원·규모우선면 아우디·에덴, 한국어 정찰제우선면 벤츠·BMW가 맞습니다."),
 ("초이스 인원이 적은 매장이 좋은가요?",
  "꼭 그렇지 않습니다. 매장마다 출근 인원과 매칭 시스템이 달라, 오히려 인원이 많은 매장이 더 다양한 초이스를 주기도 합니다."),
 ("심야에도 초이스가 되나요?",
  "에덴·업타운·아우디·BMW 등 24시간 매장은 심야에도 이용 가능하며, 미리 예약해 두면 시간과 관계없이 초이스가 세팅됩니다.")],
["wonopera","audi","eden","benz"]))

# ───────────────────────── 5. 후기 ─────────────────────────
PAGES.append(("다낭-가라오케-후기",
"다낭 가라오케 후기 모음 | 실제 방문 리뷰 정리 (2026)",
"다낭 가라오케 실제 후기를 모았습니다. 벤츠·준코·에덴·원오페라 등 한인 가라오케 8곳의 구글 별점·후기 내용과 한국인 방문객 리뷰를 매장별로 정리했습니다.",
"실제 구글 리뷰","다낭 가라오케 후기","실제 방문 리뷰",
"""
<p>다낭 가라오케 후기는 이미지와 다르게 매장마다 체감이 크게 다릅니다. 2026년 12월 <b>구글 지도 리뷰</b를 직접 확인해, 평점과 실제 후기 내용을 매장별로 정리했습니다.</p>
<h2>매장별 구글 평점·후기</h2>
""" + rank_table() + """
<h2>후기에서 자주 언급되는 포인트</h2>
<ul>
<li><b>벤츠</b> — "숫자도 많고 수질도 좋음", 사장님이 직접 출근을 보고 계신 매장으로 평이 좋습니다.</li>
<li><b>준코</b> — 정찰제라 "눈탱이 걱정 없이" 편하게 놀았다는 후기가 많고, 서비스 평가가 높습니다.</li>
<li><b>에덴</b> — 후기 696개로 최다. "한국곡도 많고 한국어 시스템이 편하다"는 평이 압도적입니다.</li>
<li><b>원오페라</b> — 구글 5.0 만점으로 "서비스 품질 다낭 최상위"라는 후기가 집중됩니다.</li>
</ul>
<div class="kbox"><b>⭐ 전체 후기 & 사진</b><br>매장별 상세 후기와 실제 사진은 각 <a href="../" style="color:var(--gold)">매장 상세 페이지</a>에서 확인하실 수 있습니다.</div>
""",
[("다낭 가라오케 후기는 어디서 본 있나요?",
  "구글 지도 리뷰와 한국인 방문객 후기를 매장별로 정리해 두었습니다. 위 표의 매장명을 누르면 상세 리뷰·사진 페이지로 이동합니다."),
 ("후기가 많은 매장이 항상 좋은가요?",
  "꼭 그렇지는 않습니다. 에덴은 후기가 가장 많고 평도 높지만, 원오페라는 후기 수는 적어도 만점(5.0)이라 스타일이 다를 뿐입니다. 본인 취향에 맞는 쪽을 고르시면 됩니다."),
 ("가장 평이 좋은 다낭 가라오케는?",
  "구글 평점 기준으로는 원오페라(5.0)와 벤츠·에덴(4.9)이 최상위권입니다. 다만 후기 수가 적어 체감 차이는 매장 스타일에 따라 다릅니다.")],
["eden","benz","wonopera","junko"]))

# ───────────────────────── 6. 밤문화 ─────────────────────────
PAGES.append(("다낭-밤문화",
"다낭 밤문화 완전 정리 | 가라오케·유흥 에티켓 (2026)",
"다낭 밤문화를 처음 즐기는 분을 위한 가이드입니다. 가라오케·클럽·마사지 등 밤문화 흐름과 한인 가라오케 이용 팁, 동선까지 한 번에 정리했습니다.",
"입문자 가이드","다낭 밤문화","입문자를 위한 정리",
"""
<p>다낭의 밤은 생각보다 단순하게 즐길 수 있습니다. 대표적으로 <b>가라오케(KTV)</b>가 밤문화의 중심에 있고, 여기에 클럽·마사지가 곁들여지죠. 처음 가시는 분을 위해 흐름을 잡았습니다.</p>
<h2>다낭 밤문화의 흐름</h2>
<ul>
<li><b>저녁 — 가라오케(KTV)</b>: 한인 단체 방문의 중심. 정찰제라 투명한 게 한인 가라오케의 최대 장점입니다.</li>
<li><b>심야 — 2차·클럽</b>: 미케비치·한강 Strip 인근에 몰려 있습니다.</li>
<li><b>새벽 — 마사지</b>: 하루를 마무리하는 стандарт 동선입니다.</li>
</ul>
<h2>가라오케 입문 팁</h2>
<ul>
<li>한팀 단위로 가면 응대가 안정적이고, 4인 이상이 무난합니다.</li>
<li>정찰제 매장(벤츠·BMW·준코 등)을 고르면 가격 투명합니다합니다.</li>
<li>24시간 매장(에덴·업타운·아우디 등)은 낮에도 가능해 동선이 자유롭습니다.</li>
</ul>
<h2>추천 매장</h2>
""" + rank_table() + """
<div class="kbox"><b>🌃 밤문화 전체 동선</b><br>가라오케→클럽→마사지까지 한 번에 잡고 싶으시면, 숙소 위치와 일정을 알려주시면 동선을 맞춤으로 짜드립니다.</div>
""",
[("다낭 밤문화는 어떻게 시작하나요?",
  "보통 저녁 가라오케로 시작해 심야 클럽·새벽 마사용으로 이어집니다. 한인 단체 방문이면 가라오케부터 잡는 게 자연스럽습니다."),
 ("다낭 가라오케는 초보도 갈만한가요?",
  "네, 정찰제 매장이 많아 부담이 적습니다. 특히 벤츠·BMW처럼 한국어 응대가 되는 매장이라 처음 가기도 편합니다."),
 ("밤문화 동선은 짜주나요?",
  "가라오케를 기준으로 클럽·마사지까지 한 동선으로 맞춰드릴 수 있습니다. 일정만 알려주시면 됩니다.")],
["benz","junko","bmw","eden"]))

# ───────────────────────── 생성 ─────────────────────────
count = 0
for kor_dir, title, desc, badge, h1, _x, body, faqs, gk in PAGES:
    outdir = os.path.join(ROOT, kor_dir)
    os.makedirs(outdir, exist_ok=True)
    html = page(kor_dir, title, desc, badge, h1, body, faqs, gk)
    with open(os.path.join(outdir, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    count += 1
    print(f"  ✓ {kor_dir}/index.html ({len(html):,}b)")

# ───────────────────────── sitemap 재생성 (메인+매장+허브) ─────────────────────────
all_urls = [("index.html", "1.0")] + \
           [(f"{KOR[p['key']]}/", "0.9") for p in DETAIL] + \
           [(f"{t[0]}/", "0.8") for t in PAGES]
sm = ['<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for path, pri in all_urls:
    sm.append(f'  <url><loc>{DOMAIN}/{quote(path)}</loc><priority>{pri}</priority></url>')
sm.append("</urlset>")
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write("\n".join(sm))
print(f"\n✅ 허브 {count}개 생성 + sitemap {len(all_urls)}개 URL로 갱신")
