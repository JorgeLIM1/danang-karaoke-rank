#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""다낭 가라오케 랭킹 사이트 빌더 — 이미지 + 구글 리뷰 반영"""
import os, shutil, json

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist", "client")
IMG = os.path.join(ROOT, "static-img")

CSS = """
:root{--gold:#d4a017;--dark:#0e1017;--card:#181c2a;--line:#2a3045;--text:#e9ebf3;--sub:#98a1bf}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:"Apple SD Gothic Neo","Noto Sans KR","Malgun Gothic",sans-serif;background:var(--dark);color:var(--text);line-height:1.75;font-size:16px}
.wrap{max-width:860px;margin:0 auto;padding:0 20px 90px}
header.hero{background:linear-gradient(165deg,#1c1235 0%,#0e1017 65%);padding:60px 20px 44px;text-align:center;border-bottom:1px solid var(--line)}
header.hero .badge{display:inline-block;background:var(--gold);color:#12141c;font-weight:700;font-size:.85rem;padding:5px 16px;border-radius:999px;margin-bottom:14px}
header.hero h1{font-size:clamp(1.5rem,4.5vw,2.3rem);letter-spacing:-.5px}
header.hero h1 em{color:var(--gold);font-style:normal}
header.hero p{color:var(--sub);margin-top:12px;font-size:.98rem}
.reserve-bar{position:sticky;top:0;z-index:20;background:#141826e6;backdrop-filter:blur(10px);border-bottom:1px solid var(--line);padding:11px 20px;display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
.reserve-bar a{text-decoration:none;font-weight:700;padding:10px 24px;border-radius:10px;font-size:1rem}
.kakao{background:#fee500;color:#191600}
.tg{background:#2aabee;color:#fff}
.rank{display:grid;grid-template-columns:110px 1fr;gap:0;background:var(--card);border:1px solid var(--line);border-radius:16px;margin-top:16px;overflow:hidden;text-decoration:none;color:inherit;transition:border-color .2s}
.rank:hover{border-color:var(--gold)}
.rank .thumb{width:110px;height:110px;object-fit:cover;grid-row:1/3}
.rank .body{padding:16px 18px}
.rank h2{font-size:1.18rem}
.rank h2 .pos{color:var(--gold);font-weight:800;margin-right:6px}
.rank .meta{color:var(--sub);font-size:.92rem;margin-top:4px}
.rank .stars{color:#f5b301;font-size:.95rem;margin-top:6px}
.rank .stars .cnt{color:var(--sub);font-size:.85rem}
section.note{margin-top:44px;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:26px}
section.note h2{color:var(--gold);font-size:1.12rem;margin-bottom:10px}
section.note li{margin:6px 0}
section.note ul{padding-left:20px}
table.price{width:100%;border-collapse:collapse;margin-top:12px;font-size:.93rem}
table.price th,table.price td{border:1px solid var(--line);padding:8px 12px;text-align:left}
table.price th{background:#222842;color:var(--sub)}
footer{color:var(--sub);text-align:center;padding:36px 20px;font-size:.83rem;border-top:1px solid var(--line);margin-top:44px}
@media(max-width:560px){.rank{grid-template-columns:86px 1fr}.rank .thumb{width:86px;height:86px}.rank .body{padding:12px 14px}}
"""

DCSS = CSS + """
nav.crumb{padding:16px 20px;font-size:.9rem;color:var(--sub);max-width:860px;margin:0 auto}
nav.crumb a{color:var(--gold);text-decoration:none}
header.dhero{background:linear-gradient(165deg,#1c1235 0%,#0e1017 70%);padding:36px 20px 30px;text-align:center;border-bottom:1px solid var(--line)}
header.dhero .badge{display:inline-block;background:var(--gold);color:#12141c;font-weight:700;padding:4px 14px;border-radius:999px;font-size:.88rem;margin-bottom:12px}
header.dhero h1{font-size:clamp(1.5rem,4.5vw,2.1rem)}
header.dhero p{color:var(--sub);margin-top:8px}
.gallery{display:grid;grid-template-columns:repeat(2,1fr);gap:8px;max-width:860px;margin:20px auto 0;padding:0 20px}
.gallery img{width:100%;height:190px;object-fit:cover;border-radius:10px;border:1px solid var(--line)}
.gallery img.wide{grid-column:1/3;height:230px}
section.dsec{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:24px;margin-top:18px}
section.dsec h2{color:var(--gold);font-size:1.08rem;margin-bottom:10px}
section.dsec li{margin:7px 0}
section.dsec ul{padding-left:20px}
.review{border-bottom:1px dashed var(--line);padding:12px 0}
.review:last-child{border-bottom:none}
.review .rstar{color:#f5b301;font-size:.9rem}
.review .rmeta{color:var(--sub);font-size:.8rem;margin-left:8px}
.review p{margin-top:4px;font-size:.95rem}
.price{font-size:1.08rem;font-weight:700;color:var(--gold)}
.cta{position:sticky;bottom:0;background:#141826f2;backdrop-filter:blur(8px);border-top:1px solid var(--line);padding:13px 20px;display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
.cta a{text-decoration:none;font-weight:700;padding:12px 26px;border-radius:10px}
.back{display:inline-block;margin-top:22px;color:var(--sub);text-decoration:none;font-size:.95rem}
.back:hover{color:var(--gold)}
@media(max-width:560px){.gallery{grid-template-columns:1fr 1fr}.gallery img{height:130px}.gallery img.wide{height:170px}}
"""

PLACES = [
{
 "key":"benz","rank":1,"name":"벤츠 가라오케","en":"Benz Karaoke",
 "addr":"132 Phạm Văn Đồng, An Hải (팜반동 한인촌 · 누민플라자 5층)",
 "rating":4.9,"reviews":264,"hours":"오후 6시 오픈 (예약제)",
 "tags":["한국인 사장 직영","예약제 전용","룸 9개","한국어 풀서비스"],
 "intro":"다낭 가라오케 1위. 팜반동 한인촌 누민플라자 5층에 자리한 한국인 사장 직영 KTV입니다. 룸 9개 전부 풀시설에 예약제 전용으로 운영되며, 한국 사장님이 직접 출근을 보고 한국 노래 D/B와 응대가 안정적이라 한한팀 단위 방문 만족도가 가장 높습니다. 구글 평점 4.9(후기 264개)로 다낭 한인 가라오케 중 최고 수준을 유지하고 있습니다.",
 "points":["한국인 사장 직영 — 정찰제, 바가지 없이 투명","룸 9개 풀시설, 예약제라 대기 없음","한국 노래 D/B·한국어 응대 완벽","팜반동 한인타운 중심 — 숙소 이동 동선最佳"],
 "reviews_list":[
   ("알렉스","지역 가이드 · 1개월 전","다낭에서 가라오케 여러곳 가봤는데 벤츠가 숫자도 많고 수질도 좋음. 미리 예약하고 오시면 더 즐거운 시간 보낼수 있어요."),
   ("Mok Lym","2주 전","노래도 신나게 부르고 서비스도 너무 완벽해서 즐겁게 친구들이 놀았습니다."),
   ("스카이","2주 전","너무 좋아요. 재방문하고 싶은 매장입니다. 잘 놀고 갑니다."),
 ],
},
{
 "key":"junko","rank":2,"name":"준코 가라오케","en":"Junco Karaoke",
 "addr":"441 Trần Hưng Đạo, An Hải (한강 Strip 인근)",
 "rating":4.5,"reviews":409,"hours":"오후 5시 오픈 ~ 심야",
 "tags":["여성 오너 운영","한국식 정찰제","프루트+맥주 세트","아메리칸 네온 분위기"],
 "intro":"다낭 가라오케 2위. 한강 Tran Hưng Đạo 거리에 위치한 미국식 네온 분위기의 대표 한인 가라오케입니다. 구글 평점 4.5에 후기 409개라는 두터운 검증력을 갖고 있으며, '여성이 소유하거나 운영함' 인증까지 완료된 매장. 정찰제 투명 운영으로 유명하고, 아가씨 Quality와 서비스 평이 다낭 최상위권입니다.",
 "points":["구글 후기 409개 — 검증된 인기 매장","정찰제 운영으로 눈탱이 걱정 없음","프루트·음식 서비스 후한 편","한강 Strip 중심, 2차 동선 좋다"],
 "reviews_list":[
   ("YKw Y","1개월 전","예약할때부터 친절하셨는데 도착했을때부터 웃으며 반겨주신다. 분위기도 좋고 즐겁게 즐기다 갑니다."),
   ("권태민","1주 전","사장님이 친절하시고 잘 챙겨 주십니다. 서비스도 많이 주시고 좋은 경험 하고 왔어요!"),
   ("박상준","3개월 전","베트남 여행중 가라오케를 3번 다녀왔는데 단연 1등. 사장님 및 직원들의 서비스가 단연 최고라 생각함. 다낭 가라오케 알아보고 있다면 여기로 오세요."),
   ("김성배","3개월 전","눈탱이 걱정 없이 정찰제로 투명하게 진행되어 마음 편히 놀다 왔습니다. 시설과 서비스 모두 만족."),
 ],
},
{
 "key":"eden","rank":3,"name":"에덴 가라오케","en":"Eden Karaoke (NEW)",
 "addr":"05 Duy Tân, Hòa Cường (에덴 플라자 호텔)",
 "rating":4.9,"reviews":696,"hours":"24시간 영업",
 "tags":["24시간 영업","한국어 시스템","최신 음향","후기 696개 다낭 최다"],
 "intro":"다낭 가라오케 3위. 에덴 플라자 호텔(05 Duy Tân)에 자리한 신개념 프리미엄 KTV로, 구글 후기 696개·평점 4.9라는 압도적 데이터로 다낭 한인 가라오케 중 후기 수가 가장 많습니다. 화려한 조명·최신 음향·한국어 지원 시스템이 특징이며, 24시간 영업을 해 낮 시간대 활용도도 높습니다.",
 "points":["구글 후기 696개 — 다낭 가라오케 최다 후기","24시간 영업 — 심야·낮 시간 모두 가능","화려한 조명·최신 음향 시설","한국어 지원 시스템 완비"],
 "reviews_list":[
   ("임경민","지역 가이드 · 4개월 전","에덴 가라오케는 화려한 조명과 최신 음향 시설을 갖추어 유흥을 즐기기에 안성맞춤. 한국어 지원 시스템이 잘 되어 있어 노래 선택이 편리하며 서비스도 친절합니다."),
   ("송현준","4개월 전","생각보다 훨씬 괜찮았어요. 처음 들어갔을 때 분위기가 깔끔했고 한국인 사장님이 친절하게 안내해줘서 편하게 이용할 수 있었어요! 한국곡도 많이 있습니다."),
   ("호태마왕","지역 가이드 · 2개월 전","큰거리리에 깨끗한 가게입니다. 남성분와서 놀기엔 부담없는 가격이고 특히 유튭추천으로 왔는데 영상과 똑같습니다."),
   ("임상현","2개월 전","늦게 갔는데도 초이스 엄청 많이 봤고 사장님 실장님 친절하고. 다낭에서 가라오케는 에덴이 정답인듯"),
 ],
},
{
 "key":"audi","rank":4,"name":"아우디 가라오케","en":"Audi Karaoke",
 "addr":"손트라구 쩐흥다오 강변 인근",
 "rating":4.5,"reviews":243,"hours":"24시간 영업",
 "tags":["최대 21룸","대형 단체","강변뷰","신축 프리미엄"],
 "intro":"다낭 가라오케 4위. 손트라 쩐흥다오 강변 인근에 자리한 신축 프리미엄 KTV로, 다낭 가라오케 중 최대 규모인 21개 룸을 운영합니다. 한국식 음향·조명과 대형 룸이 특징이라 소규모부터 대형 단체 워크숍까지 대응possible하며, 강변 야경과 함께 즐기는 분위기까지 갖춘 매장입니다.",
 "points":["최대 21룸 — 다낭 최대 규모급","대형 단체·워크숍 대응 가능","신축 시설 + 한국식 음향","손트라 강변 접근성"],
 "reviews_list":[],
},
{
 "key":"uptown","rank":5,"name":"업타운 가라오케","en":"Up Town Karaoke",
 "addr":"54 Võ Nghĩa, An Hải (미케비치 인근)",
 "rating":4.8,"reviews":394,"hours":"24시간 영업",
 "tags":["24시간 영업","최신 노래방 기계","미케비치 인근","출근 인원 다수"],
 "intro":"다낭 가라오케 5위. 미케비치 인근 Vo Nghĩa 거리에 자리한 24시간 대형 가라오케입니다. 구글 평점 4.8(후기 394개)로 인테리어나 노래방 기계가 다낭 기준 최신이라는 평이 많고, 출근 인원이 많아 골든타임에도 바로 초이스가 가능한 편입니다.",
 "points":["구글 4.8 / 후기 394개","노래방 기계 다낭 기준 최신","24시간 영업","미케비치 hotel 동선 우수"],
 "reviews_list":[
   ("오진욱","2개월 전","다낭에서 친구들과 즐거운 시간을 보내려고 업타운 가라오케에 방문했습니다. 최고입니다 ^^"),
   ("독거노인","지역 가이드 · 1개월 전","인테리어 괜찮음. 노래방 기계 다낭기준 최신. 현시점에서(26.10) 손님이 많은 이유"),
   ("한정임","7개월 전","멀리 베트남 놀러와서 좋은 추억 간직하고 갑니다. 솔까 전날엔 다른 가라오케 갔는데…”(업타운이 훨씬 좋다는 후기)"),
 ],
},
{
 "key":"the9","rank":6,"name":"더나인 가라오케","en":"Danang KTV The 9",
 "addr":"35 Lý Thánh Tông, An Hải",
 "rating":4.8,"reviews":144,"hours":"24시간 영업",
 "tags":["2026년 신규 오픈","한인 직영","컨셉룸","무료 픽업"],
 "intro":"다낭 가라오케 6위. 2026년 5월 안하이 Lý Thánh Tông에 신규 오픈한 한인 직영 KTV입니다. 구글 4.8(후기 144개)로 신매장임에도 평가가 높으며, 늦은 시간 방문에도 초이스가 되는 출근율을 보여주고 있습니다. 신규 오픈 특성상 시설이 가장 신선한 게 더나인의 강점입니다.",
 "points":["2026년 신규 오픈 — 시설이 가장 최신","한인 직영 · 정찰제","24시간 영업","신규 매장이라 룸 확보 쉬움"],
 "reviews_list":[
   ("Jinwu Che","1개월 전","사장님 소개로 처음 방문했는데 늦은 12시에 왔는데도 초이스가 돼서 재미있게 놀다 갑니다."),
 ],
},
{
 "key":"wonopera","rank":7,"name":"원오페라 가라오케","en":"One Opera Karaoke",
 "addr":"115 Nguyễn Văn Linh / 무엉탄 럭셔리 송한 호텔 4층",
 "rating":5.0,"reviews":39,"hours":"24시간 영업 · 룸 18개",
 "tags":["구글 만점 5.0","룸 18개","럭셔리 호텔 4층","리모델링 준비중"],
 "intro":"다낭 가라오케 7위. 무엉탄 럭셔리 송한 호텔 4층에 자리한 부티크 가라오케로, 구글 평점 5.0(만점)·후기 39개라는.unique한 자리를 갖고 있습니다. 룸 18개 규모에 24시간 영업하며, 매장이 의도적으로 작게 운영되는 대신 아가씨 Quality와 서비스가 다낭 최상위라는 평이 많습니다. 룸 리모델링도 준비 중이라고 합니다.",
 "points":["구글 5.0 만점 — 다낭에서 유일","룸 18개 · 24시간 영업","부티크 스타일 — 한적하고 프라이빗","서비스 Quality 다낭 최상위 평"],
 "reviews_list":[
   ("안산즐라탄","2개월 전","다낭 가라오케 진짜 많은 곳 다녀봤는데 오페라 정말 좋습니다. 5:30분 방문 7순번 받았는데 70-80명 정도 초이스 봤어요."),
   ("Kyung Hyun Kim","1개월 전","시설 매우 좋고 서비가 다낭 넘버원입니다! 정말 잘 놀다 가요. 적극추천!!"),
   ("이현준","1개월 전","한국에서 리뷰도 안하는 사람입니다. 그런데 원 가라는 리뷰하고 싶네요. 형님들 사장님들 일단 가세요... 가면 안 올 이유가 없습니다"),
 ],
},
{
 "key":"bmw","rank":8,"name":"BMW 가라오케","en":"BMW Karaoke",
 "addr":"29-31 Lê Văn Quý, Hải Châu",
 "rating":4.6,"reviews":243,"hours":"24시간 영업",
 "tags":["한국인 지분 100%","24시간 영업","정찰제","다낭 황제 로얄 브랜드 계열"],
 "intro":"다낭 가라오케 8위. Lê Văn Quý 거리에 자리한 한국인 지분 100% 운영 KTV로, '다낭 황제 로얄' 브랜드와 함께 정찰제·최다 출근·최고 수질로 무장했습니다. 24시간 영업에 사장님이 직접 운영해 직원과 손님의 간극이 없다는 평이 많고, 황제 로얄 신규 오픈 후分店 시너지도 보는 중입니다.",
 "points":["한국인 지분 100% 운영","정찰제 — 가격 명확","사장님 직영 — 예약 시 시간 딱 맞춰 초이스","24시간 영업"],
 "reviews_list":[
   ("이한식","지역 가이드 · 11개월 전","BMW만 이용해왔는데, 역시 이번에도 기대를 저버리지 않네요. 이번엔 황제를 새로 오픈하셨다고 해서 오픈 첫날 바로 방문했는데 BMW 못지않게 정말 깔끔했습니다. 항상 정찰제라 가격이 명확하고, 사장님께 예약하면 시간 딱 맞춰 바로 초이스가 들어갑니다."),
   ("DANIEL LEE","지역 가이드 · 4개월 전","여기가 탑티어입니다. 여기저기 돌아봤자 원점은 여기입니다. 사장님이 직접 운영하세요. 직원들 같은것 없습니다!"),
   ("김병진","6개월 전","힐링하러 먼곳 다낭까지 왔는데 솔직히 가라오케가 최고인 걸 느꼈고… BMW가 단연 좋았습니다."),
 ],
},
]

def stars(r):
    full = int(r)
    half = 1 if r - full >= 0.3 else 0
    return "★"*full + ("½" if half else "")

def gallery_html(key):
    import glob
    files = sorted(glob.glob(os.path.join(IMG, f"*_{key}_*.jpg")),
                   key=lambda p: int("".join(ch for ch in os.path.basename(p).split("_")[1] if ch.isdigit()) or 0))
    if not files: return ""
    imgs = []
    for idx, f in enumerate(files):
        cls = " class=\"wide\"" if idx == 0 else ""
        imgs.append(f'<img src="./img/{os.path.basename(f)[4:] if os.path.basename(f).startswith("opt_") else os.path.basename(f)}" alt="다낭 가라오케 이미지" loading="lazy"{cls}>')
    return '<div class="gallery">' + "\n".join(imgs) + '</div>'

def reviews_html(revs):
    if not revs: return ""
    items = []
    for rev in revs:
        author, meta, text = rev[0], rev[1], rev[2]
        items.append(f'''<div class="review"><span class="rstar">★★★★★</span><span class="rmeta">{author} · {meta}</span><p>“{text}”</p></div>''')
    return '<section class="dsec"><h2>구글 리뷰 (별점 5점)</h2>' + "\n".join(items) + '</section>'

# ---- build detail pages ----
for p in PLACES:
    jsonld = {
        "@context":"https://schema.org","@type":"EntertainmentBusiness",
        "name":p["name"],"address":p["addr"],
        "aggregateRating":{"@type":"AggregateRating","ratingValue":str(p["rating"]),"reviewCount":str(p["reviews"])}
    }
    rev_html = reviews_html(p["reviews_list"])
    points_li = "\n".join(f"<li>{x}</li>" for x in p["points"])
    page = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{p["name"]} | 다낭 가라오케 랭킹 {p["rank"]}위 — 가격·위치·예약 (2026)</title>
<meta name="description" content="{p["name"]} 상세 정보. {p["addr"]}. 구글 평점 {p["rating"]} (후기 {p["reviews"]}개). {p["intro"][:110]}">
<meta property="og:title" content="{p["name"]} — 다낭 가라오케 {p["rank"]}위">
<meta property="og:description" content="구글 {p["rating"]} / 후기 {p["reviews"]}개 · {p["intro"][:80]}">
<meta property="og:image" content="./img/{p["key"]}_1.jpg">
<link rel="canonical" href="https://danang-karaoke-rank.example.com/{p["key"]}.html">
<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
<style>{DCSS}</style>
</head>
<body>
<nav class="crumb"><a href="./index.html">다낭 가라오케 TOP8 랭킹</a> › {p["name"]}</nav>
<header class="dhero">
  <span class="badge">다낭 가라오케 랭킹 {p["rank"]}위</span>
  <h1>{p["name"]}</h1>
  <p>{p["addr"]} · 구글 {p["rating"]} ★ (후기 {p["reviews"]}개)</p>
</header>
{gallery_html(p["key"])}
<main class="wrap">
<section class="dsec"><h2>{p["name"]} 소개</h2><p>{p["intro"]}</p></section>
<section class="dsec"><h2>핵심 포인트</h2><ul>{points_li}</ul></section>
{rev_html}
<section class="dsec"><h2>가격 (2026 기준)</h2><p class="price">스몰룸 1인 $35~50 / 미디엄 $45~65 / VIP $60~90 (세트 기준, 매장별 상이)</p><p style="color:var(--sub);font-size:.88rem;margin-top:8px">{p["hours"]} · 매장·시즌에 따라 변동 가능. 정확한 가격은 카톡 문의.</p></section>
<section class="dsec"><h2>방문 팁</h2><p>{p["intro"][:60]}… 인원·날짜 확정 후 예약하는 게 안전합니다. 카톡 한 통이면 세팅 끝.</p></section>
<section class="dsec"><h2>예약은 한 통이면 끝</h2><ul>
<li><strong>카카오톡 오픈채팅</strong> — 날짜·인원·매장 보내주시면 예약·픽업·초이스까지</li>
<li><strong>텔레그램: @VILLAYOGI</strong></li>
<li>예약금 없음 · 정찰제 · 한국어 상담 연중무휴</li>
</ul></section>
<a class="back" href="./index.html">← 다낭 가라오케 TOP8 전체 보기</a>
</main>
<div class="cta"><a class="kakao" href="https://qr.kakao.com/talk/5SsC_UYoEzjwfa5_zrsySRfTflE-">카카오톡으로 예약하기</a><a class="tg" href="https://t.me/VILLAYOGI">텔레그램으로 예약</a></div>
<footer>© 2026 다낭 가라오케 랭킹</footer>
</body>
</html>'''
    with open(os.path.join(DIST, f"{p['key']}.html"), "w", encoding="utf-8") as f:
        f.write(page)

# ---- build index ----
rank_cards = []
for p in PLACES:
    star = stars(p["rating"])
    thumb = f"./img/{p['key']}_1.jpg"
    tags = "".join(f'<span class="tag">{t}</span>' for t in p["tags"][:3])
    rank_cards.append(f'''<a class="rank" href="./{p["key"]}.html">
<img class="thumb" src="{thumb}" alt="{p["name"]} 사진" loading="lazy">
<div class="body"><h2><span class="pos">{p["rank"]}</span>{p["name"]}</h2>
<p class="meta">{p["addr"].split("(")[0].strip()} · {p["hours"]}</p>
<p class="stars">{star} <span class="cnt">구글 {p["rating"]} / 후기 {p["reviews"]}개</span></p>
<div>{tags}</div></div></a>''')

jsonld_list = {
    "@context":"https://schema.org","@type":"ItemList",
    "name":"다낭 가라오케 추천 랭킹 TOP8","itemListOrder":"https://schema.org/ItemListOrderAscending","numberOfItems":8,
    "itemListElement":[{"@type":"ListItem","position":p["rank"],"name":p["name"],"url":f"https://danang-karaoke-rank.example.com/{p['key']}.html"} for p in PLACES]
}

faq_schema = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": "다낭 가라오케 가격은 얼마인가요?", "acceptedAnswer": {"@type": "Answer", "text": "매장과 룸 등급에 따라 다릅니다. 보통 스몰룸 1인 35~50달러, 미디엄 45~65달러, VIP룸 60~90달러 수준이며, 세트 기준으로 매장별 상이합니다."}},
        {"@type": "Question", "name": "다낭 가라오케 예약은 어떻게 하나요?", "acceptedAnswer": {"@type": "Answer", "text": "카카오톡 오픈채팅(https://qr.kakao.com/talk/5SsC_UYoEzjwfa5_zrsySRfTflE-) 또는 텔레그램(@VILLAYOGI)으로 날짜·인원·매장을 보내주시면 예약·픽업·초이스까지 한 번에 처리해 드립니다. 예약금 없이 정찰제입니다."}},
        {"@type": "Question", "name": "다낭 가라오케 추천 매장은 어디인가요?", "acceptedAnswer": {"@type": "Answer", "text": "2026년 12월 구글 리뷰 기준 1위 벤츠 가라오케(팜반동 한인촌, 4.9점/후기 264개), 2위 준코 가라오케(한강, 4.5점/409개), 3위 에덴 가라오케(24시간 영업, 4.9점/696개)입니다."}}
    ]
}
index = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>다낭 가라오케 추천 랭킹 TOP8 | 가격·리뷰·예약 한곳에서 (2026)</title>
<meta name="description" content="다낭 가라오케 TOP8 종합 랭킹. 1위 벤츠, 2위 준코, 3위 에덴. 구글 리뷰·별점·사진과 통합 예약까지 — 카톡 오픈채팅.">
<meta property="og:title" content="다낭 가라오케 추천 랭킹 TOP8 (2026)">
<meta property="og:description" content="1위 벤츠 · 2위 준코 · 3위 에덴. 사진·구글 리뷰까지 넣은 다낭 가라오케 완전 랭킹.">
<meta property="og:image" content="./img/benz_1.jpg">
<link rel="canonical" href="https://danang-karaoke-rank.example.com/">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<meta name="keywords" content="다낭가라오케, 다낭 가라오케 추천, 다낭 가라오케 예약, 다낭 한인 가라오케, 다낭 노래방, 다낭 밤문화, 다낭 가라오케 가격">
<script type="application/ld+json">{json.dumps(jsonld_list, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(faq_schema, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<header class="hero">
  <span class="badge">2026 시즌 업데이트</span>
  <h1>다낭 가라오케 <em>TOP 8</em> 통합 랭킹</h1>
  <p>1위 벤츠 · 2위 준코 · 3위 에덴 — 구글 리뷰·사진까지 검증한 매장만 랭킹에 담았습니다.<br>예약은 한 사람, 카카오톡 오픈채팅이 전부 받습니다.</p>
</header>
<nav class="reserve-bar">
  <a class="kakao" href="https://qr.kakao.com/talk/5SsC_UYoEzjwfa5_zrsySRfTflE-">카카오톡 예약</a>
  <a class="tg" href="https://t.me/VILLAYOGI">텔레그램 예약</a>
</nav>
<main class="wrap">
{''.join(rank_cards)}
<section class="note"><h2>价格 가이드 — 다낭 가라오케 비용 기준 (2026)</h2>
<table class="price"><tr><th>룸 구분</th><th>1인 가격</th><th>비고</th></tr>
<tr><td>스몰룸</td><td>$35~50</td><td>2~4인</td></tr>
<tr><td>미디엄</td><td>$45~65</td><td>4~8인 · 세트 포함</td></tr>
<tr><td>VIP룸</td><td>$60~90</td><td>프리미엄 · 대형</td></tr></table>
<p style="color:var(--sub);font-size:.88rem;margin-top:10px">매장·시즌·환율에 따라 변동됩니다. 정확한 견시는 카톡으로.</p></section>
<section class="note"><h2>랭킹 기준</h2><ul>
<li>구글 지도 평점·후기 수 (2026년 12월 직접 확인)</li>
<li>한국인 사장님/한인 직영 여부, 정찰제 운영 여부</li>
<li>출근 인원(초이스 가능성), 한국어 서비스 수준</li>
<li>한국인들이 자주 가는 곳 여부 (한인 가이드 사이트 교차 확인)</li>
</ul></section>
</main>
<footer>© 2026 다낭 가라오케 랭킹 · 예약: 카카오톡 오픈채팅 / 텔레그램 @VILLAYOGI</footer>
</body>
</html>'''

with open(os.path.join(DIST, "index.html"), "w", encoding="utf-8") as f:
    f.write(index)

# move images into dist/client/img
os.makedirs(os.path.join(DIST, "img"), exist_ok=True)
for f in os.listdir(IMG):
    if f.startswith("opt_"):
        shutil.copy(os.path.join(IMG, f), os.path.join(DIST, "img", f[4:]))

print("done")
