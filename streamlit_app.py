import json

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(page_title="꼬마 여행단의 짐 싸기 여행", page_icon="🧳", layout="wide")

ITEMS = {
    "book": {"name": "책", "weight": 70, "color": "#ffd166"},
    "shirt": {"name": "티셔츠", "weight": 35, "color": "#ff8fab"},
    "pants": {"name": "바지", "weight": 125, "color": "#8ecae6"},
    "shoes": {"name": "운동화", "weight": 160, "color": "#b8e0a5"},
    "towel": {"name": "수건", "weight": 55, "color": "#cdb4db"},
    "bottle": {"name": "물병", "weight": 100, "color": "#90dbf4"},
    "camera": {"name": "카메라", "weight": 95, "color": "#adb5bd"},
    "hat": {"name": "모자", "weight": 30, "color": "#f4a261"},
    "charger": {"name": "충전기", "weight": 38, "color": "#c3aed6"},
    "umbrella": {"name": "우산", "weight": 80, "color": "#90be6d"},
    "backpack": {"name": "배낭", "weight": 227, "color": "#f4a261"},
    "coat": {"name": "겨울 외투", "weight": 210, "color": "#9db4d8"},
    "toiletry": {"name": "세면도구", "weight": 120, "color": "#a8dadc"},
    "pajamas": {"name": "잠옷", "weight": 113, "color": "#cdb4db"},
    "tablet": {"name": "태블릿", "weight": 60, "color": "#adb5bd"},
    "teddy": {"name": "곰 인형", "weight": 147, "color": "#d9a679"},
    "headphones": {"name": "헤드폰", "weight": 40, "color": "#b8b8d1"},
    "sunglasses": {"name": "선글라스", "weight": 20, "color": "#f6bd60"},
    "socks": {"name": "양말", "weight": 60, "color": "#ffd6a5"},
    "shirt_dry": {"name": "운동복", "weight": 90, "color": "#9bf6d5"},
    "shampoo": {"name": "샴푸", "weight": 135, "color": "#caf0f8"},
    "sunscreen": {"name": "선크림", "weight": 70, "color": "#ffe066"},
    "washbag": {"name": "세면 파우치", "weight": 152, "color": "#e4c1f9"},
    "passport": {"name": "여권", "weight": 10, "color": "#90cdf4"},
    "notebook": {"name": "여행 노트", "weight": 80, "color": "#caffbf"},
    "sandwich": {"name": "샌드위치", "weight": 45, "color": "#ffc9c9"},
    "apple": {"name": "사과", "weight": 30, "color": "#ffadad"},
    "fan": {"name": "휴대용 선풍기", "weight": 110, "color": "#bde0fe"},
    "beachball": {"name": "비치볼", "weight": 150, "color": "#ffca8a"},
    "guidebook": {"name": "여행 책자", "weight": 185, "color": "#bdb2ff"},
    "swimwear": {"name": "수영복", "weight": 145, "color": "#ffafcc"},
    "flask": {"name": "보온병", "weight": 120, "color": "#a0c4ff"},
    "firstaid": {"name": "응급 키트", "weight": 100, "color": "#ffb3c1"},
    "powerbank": {"name": "보조 배터리", "weight": 178, "color": "#b9fbc0"},
    "earbuds": {"name": "이어폰", "weight": 40, "color": "#c5b9ff"},
    "watch": {"name": "손목시계", "weight": 20, "color": "#a5d8ff"},
    "keys": {"name": "열쇠", "weight": 10, "color": "#d8d8d8"},
    "slippers": {"name": "실내화", "weight": 85, "color": "#ffddd2"},
    "gloves": {"name": "장갑", "weight": 50, "color": "#cce3de"},
    "map": {"name": "지도", "weight": 42, "color": "#fff1a8"},
    "perfume": {"name": "향수", "weight": 68, "color": "#d0bdf4"},
    "scarf": {"name": "목도리", "weight": 80, "color": "#fec89a"},
    "raincoat": {"name": "우비", "weight": 193, "color": "#99d98c"},
    "binoculars": {"name": "쌍안경", "weight": 205, "color": "#7ea6d8"},
    "tent": {"name": "캠핑 텐트", "weight": 800, "color": "#f4a261"},
    "sleeping_bag": {"name": "침낭", "weight": 350, "color": "#b9a5e5"},
    "folding_chair": {"name": "접이식 의자", "weight": 520, "color": "#7fc8e8"},
    "camping_gear": {"name": "캠핑 장비 가방", "weight": 785, "color": "#e6a56c"},
    "travel_car_seat": {"name": "여행용 카시트", "weight": 677, "color": "#8fafd9"},
}

APP_HTML = r"""
<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  @import url("https://fonts.googleapis.com/css2?family=Jua&display=swap");
  * { box-sizing: border-box; }
  body {
    margin: 0;
    color: #332b44;
    background: linear-gradient(180deg, #d8efff 0%, #f5fbff 48%, #dce5ed 48%, #cbd6df 100%);
    font-family: "Jua", "Apple SD Gothic Neo", "Malgun Gothic", sans-serif;
  }
  .app { max-width: 1440px; margin: 0 auto; padding: 24px 26px 34px; }
  .hero {
    position: relative; overflow: hidden;
    display: flex; align-items: center; gap: 18px; padding: 20px 24px;
    border: 2px solid #f4d9b8; border-radius: 25px;
    background: linear-gradient(110deg, #eff9ff, #fff4df 68%, #ffe9f0);
  }
  .hero-badge {
    display: grid; flex: 0 0 76px; height: 76px; place-items: center;
    border-radius: 22px; background: #fff; font-size: 45px;
    box-shadow: 0 4px 0 #f1d3b7;
  }
  h1 {
    margin: 0 0 6px; font-family: "Jua", "Apple SD Gothic Neo", sans-serif;
    font-size: clamp(26px, 4vw, 36px); letter-spacing: .01em;
    text-shadow: 2px 2px 0 #fff, 3px 3px 0 rgba(128,103,199,.16);
  }
  .hero p { margin: 0; color: #665c75; line-height: 1.5; font-size: 17px; }
  .airport-decor { display: flex; align-items: center; gap: 14px; margin-left: auto; }
  .hero-plane { font-size: 55px; }
  .music-control { margin-left: auto; color: #fff; background: #627da4; white-space: nowrap; }
  .music-control[aria-pressed="false"] { color: #514d63; background: #e6e1ea; }
  .music-status { margin: 0; color: #506f7f; font-size: 12px; font-weight: 700; }
  .departure-board {
    padding: 10px 13px; border: 3px solid #514d63; border-radius: 9px;
    color: #e9f4b4; background: #343247; font-size: 12px; font-weight: 900;
    letter-spacing: .08em; white-space: nowrap;
  }
  .departure-board strong { display: block; margin-top: 4px; color: #fff; font-size: 15px; }
  .panel {
    margin-top: 16px; padding: 18px; border: 2px solid #eee4d8;
    border-radius: 22px; background: #fff;
    box-shadow: 0 4px 0 #f4eee8;
  }
  .learning-brief {
    margin: 14px 0 18px; padding: 17px;
    border: 2px dashed #8bbbd0; border-radius: 18px;
    background: linear-gradient(120deg, #effaff, #fff8e9);
  }
  .learning-brief-header { display: flex; align-items: flex-start; justify-content: space-between; gap: 12px; }
  .learning-brief-kicker { color: #47798e; font-size: 13px; font-weight: 900; }
  .learning-brief h3 {
    margin: 3px 0 4px; color: #4e6382;
    font-family: "Jua", "Apple SD Gothic Neo", sans-serif; font-size: 21px;
  }
  .learning-brief-intro { margin: 0; color: #665c75; line-height: 1.5; }
  .learning-brief-stamp {
    flex: 0 0 auto; padding: 6px 9px; transform: rotate(2deg);
    border: 2px solid #e8ad68; border-radius: 8px; color: #986333;
    background: #fff8e9; font-size: 12px; font-weight: 900; text-align: center;
  }
  .learning-brief-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 11px; margin-top: 12px; }
  .learning-brief-card { padding: 11px 13px; border: 1px solid #dce8ed; border-radius: 13px; background: rgba(255, 255, 255, .86); }
  .learning-brief-card h4 { margin: 0 0 6px; color: #596781; font-size: 15px; }
  .learning-brief-card ul, .learning-brief-card ol { margin: 0; padding-left: 21px; color: #665c75; line-height: 1.55; }
  .learning-brief-card li + li { margin-top: 3px; }
  .target-row { display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap; }
  .mode-buttons { display: flex; gap: 8px; }
  .difficulty-controls { display: flex; align-items: center; gap: 8px; margin-top: 10px; flex-wrap: wrap; }
  .difficulty-controls button { padding: 7px 10px; font-size: 13px; }
  .difficulty-controls small { flex-basis: 100%; color: #756c80; }
  button {
    border: 0; border-radius: 13px; padding: 10px 15px; color: #443850;
    background: #f3edf7; font: inherit; font-family: "Jua", "Apple SD Gothic Neo", sans-serif;
    font-size: 15px; cursor: pointer;
    transition: transform .12s, box-shadow .12s, background .12s;
  }
  button:hover { transform: translateY(-2px); box-shadow: 0 3px 0 #dfd4e7; }
  button:focus-visible { outline: 3px solid #6c63ff; outline-offset: 2px; }
  button.active { color: #fff; background: #8067c7; }
  .new-problem { color: #fff; background: #ff8c69; }
  .target-setting { display: flex; align-items: center; gap: 10px; font-weight: 700; }
  input[type=number] {
    width: 110px; padding: 9px 10px; border: 2px solid #dfd5e8;
    border-radius: 12px; font: inherit; font-weight: 700;
  }
  .problem-copy { margin: 14px 0 0; font-size: 18px; font-weight: 700; }
  .suitcase-options {
    display: grid; grid-template-columns: repeat(6, minmax(0, 1fr));
    gap: 10px; margin-top: 14px;
  }
  .suitcase-option {
    display: flex; min-width: 0; flex-direction: column; align-items: center;
    gap: 7px; padding: 10px 6px; border: 2px solid #eee4d8;
    background: #fffdf9; font-size: 13px;
  }
  .suitcase-option.selected { border-color: #8067c7; background: #f4efff; box-shadow: 0 3px 0 #d9cdef; }
  .suitcase-option-art {
    position: relative; display: grid; width: 76px; height: 56px; place-items: center;
    border-radius: 12px; background: #f5f1fb;
  }
  .suitcase-option-art svg { width: 64px; height: 48px; }
  .suitcase-motif { position: absolute; right: 12px; bottom: 8px; font-size: 15px; }
  .destination-heading { margin-top: 20px; }
  .destination-options {
    display: grid; grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: 9px; margin-top: 10px;
  }
  .destination-option {
    display: flex; min-width: 0; align-items: center; gap: 8px;
    padding: 10px; border: 2px solid #e4e9ef; background: #f8fbff;
    text-align: left;
  }
  .destination-option.selected { border-color: #58a987; background: #eaf8f1; box-shadow: 0 3px 0 #c9e8d8; }
  .destination-flag { font-size: 23px; }
  .destination-name { display: block; font-size: 13px; font-weight: 900; }
  .destination-country { display: block; margin-top: 2px; color: #756c80; font-size: 11px; }
  .destination-banner { margin: 8px 0 0; color: #506f7f; font-weight: 800; }
  .start-journey { display: block; margin: 16px auto 0; color: #fff; background: #58a987; }
  .start-journey:disabled { color: #746c7c; background: #e8e2eb; cursor: not-allowed; }
  .passport-card {
    max-width: 620px; margin: 14px auto 0; padding: 22px;
    border: 2px solid #d5bf82; border-radius: 20px;
    background: linear-gradient(135deg, #fffdf2, #fff3d4);
    box-shadow: 0 5px 0 #eadbb3;
  }
  .passport-stamp {
    display: flex; align-items: center; justify-content: space-between;
    gap: 12px; margin-bottom: 14px; padding: 10px 13px;
    border: 2px dashed #b39a57; border-radius: 14px;
    color: #755d32; background: rgba(255, 248, 217, .88);
  }
  .passport-stamp strong { font-size: 18px; }
  .passport-stamp span:last-child {
    padding: 7px 9px; border: 2px solid #b39a57; border-radius: 50%;
    transform: rotate(-7deg); font-size: 12px; font-weight: 900;
  }
  .passport-summary {
    display: grid; gap: 7px; margin: 16px 0; padding: 13px;
    border-radius: 13px; background: rgba(255, 255, 255, .75);
    font-weight: 800;
  }
  .passport-field { display: grid; gap: 7px; font-weight: 800; }
  .passport-field input {
    width: 100%; padding: 11px 12px; border: 2px solid #d8c99f;
    border-radius: 12px; font: inherit;
  }
  .passport-actions { display: flex; justify-content: center; gap: 10px; margin-top: 16px; }
  .passport-back { color: #625a69; background: #eee9f2; }
  .passport-submit { color: #fff; background: #58a987; }
  .traveler-banner {
    display: flex; align-items: center; justify-content: space-between;
    gap: 14px; margin-bottom: 16px; padding: 16px 18px;
    border: 2px solid #d8cced; border-radius: 18px;
    background: linear-gradient(100deg, #f8f3ff, #fff7e8 65%, #edfaff);
  }
  .traveler-banner-copy strong {
    display: block; color: #5d4a83; font-size: clamp(20px, 3vw, 28px);
  }
  .traveler-banner-copy span { display: block; margin-top: 4px; color: #756c80; font-weight: 700; }
  .traveler-badge {
    flex: 0 0 auto; display: grid; width: 72px; height: 72px; place-items: center;
    border: 3px solid #fff; border-radius: 50%; background: #ffd77a;
    box-shadow: 0 4px 0 #e4ba5c; font-size: 38px;
  }
  .game-grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 16px; }
  h2 {
    margin: 0 0 4px; font-family: "Jua", "Apple SD Gothic Neo", sans-serif;
    font-size: 23px; letter-spacing: .01em;
  }
  .hint { margin: 0 0 13px; color: #756c80; font-size: 17px; line-height: 1.35; }
  .conveyor-window {
    position: relative; min-height: 205px; overflow: hidden; padding: 36px 0 20px;
    border: 2px solid #b7c8d6; border-radius: 15px;
    cursor: grab; touch-action: pan-y; user-select: none;
    background:
      linear-gradient(180deg, transparent 0 72%, rgba(126, 151, 169, .45) 72% 75%, #cbd6df 75%),
      repeating-linear-gradient(90deg, transparent 0 102px, rgba(255, 255, 255, .86) 102px 108px),
      linear-gradient(180deg, #9bd4f5 0%, #eaf8ff 72%, #dce8f0 72%);
  }
  .conveyor-window.dragging { cursor: grabbing; }
  .conveyor-window::before {
    position: absolute; top: 7px; left: 10px; padding: 4px 8px;
    border-radius: 5px; color: #f9f4c8; background: #37445c;
    content: "✈  AIRPORT · BAGGAGE CHECK-IN"; font-size: 10px;
    font-weight: 900; letter-spacing: .06em;
  }
  .conveyor-track {
    position: relative; z-index: 1; display: flex; width: max-content;
    animation: conveyor-move 70s linear infinite;
  }
  .conveyor-group { display: flex; flex: 0 0 auto; gap: 10px; padding-right: 10px; }
  @keyframes conveyor-move { to { transform: translateX(-50%); } }
  .item-card {
    flex: 0 0 112px; padding: 9px 7px; text-align: center;
    border: 2px solid #f1e8dd; border-radius: 17px; background: #fffdf9;
    cursor: grab; user-select: none;
  }
  .item-card:active { cursor: grabbing; }
  .item-card:hover { border-color: #ffbd8b; }
  .conveyor-window .item-card button:hover { transform: none; box-shadow: none; }
  .item-card .add-button:disabled { background: #aaa1ad; cursor: not-allowed; }
  .conveyor-belt {
    position: absolute; right: 0; bottom: 0; left: 0; height: 15px;
    border: 2px solid #796c83; border-radius: 99px;
    background: repeating-linear-gradient(105deg, #c8bdcf 0 12px, #a99caf 12px 24px);
    animation: belt-roll .8s linear infinite;
  }
  @keyframes belt-roll { to { background-position: 24px 0; } }
  .conveyor-belt::before, .conveyor-belt::after {
    position: absolute; top: 2px; width: 7px; height: 7px;
    border-radius: 50%; background: #74677d; content: "";
  }
  .conveyor-belt::before { left: 8px; }
  .conveyor-belt::after { right: 8px; }
  .item-art {
    display: grid; width: 66px; height: 62px; margin: 0 auto 4px;
    place-items: center; border-radius: 19px;
  }
  .item-art svg { width: 58px; height: 52px; overflow: visible; }
  .item-art svg path { stroke-linecap: round; stroke-linejoin: round; }
  .item-name { display: block; overflow: hidden; font-size: 13px; font-weight: 800; text-overflow: ellipsis; white-space: nowrap; }
  .item-weight { display: block; margin-top: 2px; color: #766d7f; font-size: 12px; }
  .add-button { width: 100%; margin-top: 7px; padding: 7px 4px; border-radius: 10px; color: #fff; background: #58a987; font-size: 12px; }
  .suitcase-zone {
    min-height: 340px; padding: 13px; border: 3px dashed #c9b5e5;
    border-radius: 20px; background: #fbf8ff; text-align: center;
    transition: background .15s, border-color .15s, transform .15s;
  }
  .suitcase-zone.over, .suitcase-zone.packing { border-color: #ff9a76; background: #fff1e9; transform: scale(1.01); }
  .suitcase-visual { position: relative; width: min(390px, 100%); margin: 0 auto; }
  .suitcase-art { display: block; width: 100%; height: auto; }
  #suitcase-lid {
    transform-box: view-box; transform-origin: 113px 56px;
    transition: transform .24s ease;
  }
  .suitcase-zone.over #suitcase-lid,
  .suitcase-zone.packing #suitcase-lid { transform: rotate(-24deg) translateY(-5px); }
  .drop-hint {
    position: absolute; top: 56%; right: 12%; left: 12%; z-index: 1;
    margin: 0; color: #51486a; font-size: 13px; font-weight: 800;
  }
  .suitcase-zone:not(.empty) .drop-hint { display: none; }
  .bag-items {
    position: absolute; top: 50%; right: 17%; left: 17%; z-index: 2;
    display: flex; height: 38%; justify-content: center; align-content: flex-start;
    gap: 4px; overflow-y: auto; flex-wrap: wrap;
  }
  .bag-item {
    display: flex; align-items: center; gap: 3px; padding: 2px 4px;
    border: 1px solid #e8dff1; border-radius: 9px; background: rgba(255, 255, 255, .94);
    font-size: 9px; font-weight: 700; cursor: grab;
  }
  .bag-item svg { width: 22px; height: 19px; }
  .remove-button { padding: 1px 4px; color: #fff; background: #e87979; font-size: 10px; }
  .clear-button { margin-top: 10px; padding: 8px 12px; color: #6f6479; background: #eee9f2; font-size: 13px; }
  .stats { display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; }
  .stat { padding: 13px; border-radius: 16px; background: #f8f4fc; text-align: center; }
  .stat-label { display: block; color: #756a82; font-size: 13px; font-weight: 700; }
  .stat-value { display: block; margin-top: 4px; font-size: 23px; font-weight: 900; }
  .calculation-notes { display: block; margin-top: 16px; }
  .calculation-notes textarea {
    display: block; width: 100%; min-height: 100px; margin-top: 7px; padding: 10px 12px;
    border: 2px solid #dfd5e8; border-radius: 12px; font: inherit; resize: vertical;
  }
  .calculation-notes small { display: block; margin-top: 5px; color: #756c80; }
  .progress-track { height: 13px; margin-top: 13px; overflow: hidden; border-radius: 99px; background: #eee8f2; }
  .progress-bar { width: 0; height: 100%; border-radius: inherit; background: linear-gradient(90deg, #86d6aa, #ffc766); transition: width .25s; }
  .feedback { margin: 14px 0 0; padding: 12px 14px; border-radius: 14px; font-weight: 800; }
  .feedback.good { color: #256c4b; background: #e5f8ec; }
  .feedback.near { color: #66528b; background: #f0eafe; }
  .certificate-modal {
    position: fixed; inset: 0; z-index: 1000; display: grid; place-items: center;
    padding: 20px; background: rgba(35, 42, 59, .66); backdrop-filter: blur(4px);
  }
  .certificate {
    position: relative; width: min(650px, 100%); max-height: calc(100vh - 40px);
    overflow-y: auto; padding: 26px 20px 20px; border: 4px double #d6ad58;
    border-radius: 20px; background: linear-gradient(135deg, #fffdf1, #fff5dc);
    box-shadow: 0 18px 60px rgba(27, 31, 45, .32); text-align: center;
    animation: certificate-pop .24s ease-out;
  }
  @keyframes certificate-pop { from { opacity: 0; transform: scale(.88); } to { opacity: 1; transform: scale(1); } }
  .certificate-close {
    position: absolute; top: 8px; right: 8px; width: 36px; height: 36px;
    padding: 0; border-radius: 50%; color: #614c2a; background: #f1e4c5;
    font-size: 24px; line-height: 1;
  }
  .certificate-ribbon {
    display: inline-block; margin: 0; padding: 6px 13px;
    border-radius: 99px; color: #fff; background: #d3a33c;
    font-size: 13px; font-weight: 900; letter-spacing: .04em;
  }
  .certificate h3 { margin: 10px 0 4px; color: #614c2a; font-size: 24px; }
  .certificate-date { margin: 0; color: #85734f; font-size: 13px; }
  .certificate-destination { margin: 8px 0; color: #506f7f; font-weight: 800; }
  .certificate-copy { margin: 10px 0 14px; color: #61543e; font-weight: 700; }
  .packed-items {
    display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 7px; max-width: 600px; margin: 0 auto; padding: 0; list-style: none;
    text-align: left;
  }
  .packed-items li {
    display: flex; justify-content: space-between; gap: 8px; padding: 8px 10px;
    border: 1px solid #eee1c5; border-radius: 11px; background: #fff;
    font-size: 13px; font-weight: 700;
  }
  .packed-items strong { color: #78602f; white-space: nowrap; }
  .certificate-total {
    display: flex; justify-content: center; align-items: center; gap: 10px;
    margin-top: 13px; color: #614c2a; font-weight: 800;
  }
  .certificate-total strong { font-size: 21px; }
  .certificate-signoff { margin: 18px 0 0; color: #7b6540; font-weight: 700; }
  .feedback.limit { color: #9c5735; background: #fff0df; }
  .check-modal {
    position: fixed; inset: 0; z-index: 1050; display: grid; place-items: center;
    padding: 20px; background: rgba(35, 42, 59, .66); backdrop-filter: blur(4px);
  }
  .check-card {
    width: min(480px, 100%); padding: 28px 24px 22px;
    border: 4px solid #eee2a6; border-radius: 24px;
    background: linear-gradient(135deg, #fffdf4, #eefaff);
    box-shadow: 0 18px 55px rgba(27, 31, 45, .32); text-align: center;
  }
  .check-card.success { border-color: #78c69a; background: linear-gradient(135deg, #f4fff7, #fff8df); }
  .check-icon { margin: 0; font-size: 58px; }
  .check-card h2 { margin: 8px 0; }
  .check-message { margin: 8px 0 18px; color: #665c75; line-height: 1.6; font-weight: 800; }
  .check-actions { display: flex; justify-content: center; gap: 10px; }
  .check-dismiss { color: #514d63; background: #eee9f2; }
  .check-certificate { color: #fff; background: #58a987; }
  .check-answer-button {
    display: block; margin: 14px auto 0; min-width: 180px;
    color: #fff; background: #8067c7; font-size: 16px;
  }
  .destination-name,
  .item-name,
  .item-weight,
  .stat-value,
  .passport-field,
  .passport-summary,
  .traveler-banner-copy strong,
  .certificate h3,
  .check-card h2,
  .warning-card h2,
  .departure-copy,
  .feedback,
  .problem-copy {
    font-family: "Jua", "Apple SD Gothic Neo", sans-serif;
  }
  .passport-field input,
  input[type=number],
  .certificate-copy,
  .certificate-destination,
  .check-message,
  .warning-message,
  .traveler-banner-copy span,
  .answer {
    font-family: "Jua", "Apple SD Gothic Neo", sans-serif;
  }
  .certificate.folding {
    transform-origin: center bottom;
    animation: certificate-fold 1.35s cubic-bezier(.6,-.15,.35,1.25) forwards;
  }
  .certificate.folding::after {
    position: absolute; inset: 0; z-index: 2; display: grid; place-items: center;
    border-radius: inherit; color: #fff; content: "✦  ✧  ✦"; font-size: 42px;
    text-shadow: 0 0 12px #fff, 0 0 30px #f4c84e;
    background: linear-gradient(125deg, transparent 34%, rgba(255,255,255,.92) 49%, rgba(255,218,112,.58) 52%, transparent 66%);
    background-size: 250% 100%;
    pointer-events: none;
    animation: certificate-sparkle 1.35s ease-out forwards;
  }
  @keyframes certificate-fold {
    0% { opacity: 1; transform: perspective(1000px) rotateX(0) rotateY(0) scale(1); }
    22% { opacity: 1; transform: perspective(1000px) rotateX(12deg) scale(.98,.9); }
    44% { opacity: 1; transform: perspective(1000px) rotateX(-17deg) rotateY(-8deg) scale(.94,.65); }
    66% { opacity: 1; transform: perspective(1000px) rotateX(26deg) rotateY(9deg) scale(.78,.4); }
    84% { opacity: .9; transform: perspective(1000px) rotateX(-14deg) rotateY(16deg) scale(.5,.2) translateY(-18px); }
    100% { opacity: 0; filter: drop-shadow(0 0 22px #ffe58d); transform: perspective(1000px) rotateX(65deg) rotateY(25deg) scale(.08) translateY(-85px); }
  }
  @keyframes certificate-sparkle {
    0% { opacity: 0; background-position: -180% 0; }
    35% { opacity: 1; }
    100% { opacity: 0; background-position: 180% 0; }
  }
  .departure-modal {
    position: fixed; inset: 0; z-index: 1200; display: grid;
    overflow: hidden; place-items: center;
    background: linear-gradient(180deg, #91d8f6 0 62%, #d4d9c1 62% 68%, #69746f 68% 100%);
  }
  .departure-modal.hidden { display: none; }
  .departure-copy {
    position: absolute; top: 30px; z-index: 4;
    margin: 0; padding: 10px 20px; border: 3px solid rgba(255,255,255,.86);
    border-radius: 99px; color: #4d5a72; background: rgba(255,255,255,.88);
    font-size: clamp(17px, 3vw, 25px); font-weight: 900;
  }
  .airport-sun {
    position: absolute; top: 70px; right: 13%; width: 82px; height: 82px;
    border-radius: 50%; background: #ffe28a; box-shadow: 0 0 35px #fff1ad;
  }
  .airport-tower {
    position: absolute; left: 9%; bottom: 25%;
    width: 86px; height: 150px; border: 4px solid #536277;
    border-radius: 8px 8px 3px 3px; background: #eef3f4;
  }
  .airport-tower::before {
    position: absolute; top: -48px; left: -12px; width: 102px; height: 38px;
    border: 4px solid #536277; border-radius: 12px 12px 3px 3px;
    background: #78c4de; content: "";
  }
  .airport-tower::after {
    position: absolute; bottom: -20px; left: 50%; width: 8px; height: 20px;
    background: #536277; content: ""; transform: translateX(-50%);
  }
  .runway {
    position: absolute; right: -10%; bottom: 4%; left: -10%;
    height: 120px; border-top: 5px solid #eef1f0;
    background: repeating-linear-gradient(90deg, #69746f 0 70px, #7c8580 70px 140px);
    transform: perspective(280px) rotateX(22deg);
  }
  .runway::after {
    position: absolute; top: 52px; right: 0; left: 0; height: 7px;
    background: repeating-linear-gradient(90deg, #fff 0 48px, transparent 48px 92px);
    content: "";
  }
  .departure-plane {
    position: absolute; left: -22%; bottom: 13%; z-index: 3;
    font-size: clamp(70px, 10vw, 120px); line-height: 1;
    filter: drop-shadow(0 12px 8px rgba(53,72,91,.25));
  }
  .departure-modal.departing .departure-plane {
    animation: plane-takeoff 2s cubic-bezier(.45,.05,.55,.95) forwards;
  }
  .departure-modal.departing .departure-copy {
    animation: departure-copy .8s ease-out forwards;
  }
  .departure-continue {
    position: absolute; bottom: 28px; z-index: 5;
    padding: 13px 22px; border: 3px solid rgba(255,255,255,.9);
    border-radius: 99px; color: #fff; background: #627da4;
    box-shadow: 0 5px 0 #405b7f, 0 0 24px rgba(255,255,255,.55);
    font-size: 18px; font-weight: 900;
  }
  .departure-modal.ready .departure-continue {
    animation: departure-button-pop .45s cubic-bezier(.2,1.5,.5,1) both;
  }
  @keyframes departure-button-pop {
    from { opacity: 0; transform: translateY(16px) scale(.8); }
    to { opacity: 1; transform: translateY(0) scale(1); }
  }
  @keyframes plane-takeoff {
    0% { left: -22%; bottom: 13%; transform: rotate(-2deg) scale(.75); }
    40% { left: 22%; bottom: 13%; transform: rotate(0) scale(.92); }
    42% { left: 24%; bottom: 20%; transform: rotate(-8deg) scale(.92); }
    100% { left: 78%; bottom: 58%; transform: rotate(-18deg) scale(.42); }
  }
  @keyframes departure-copy {
    0% { opacity: 0; transform: translateY(-12px); }
    100% { opacity: 1; transform: translateY(0); }
  }
  .warning-modal {
    position: fixed; inset: 0; z-index: 1100; display: grid; place-items: center;
    padding: 20px; background: rgba(67, 25, 30, .68); backdrop-filter: blur(4px);
  }
  .warning-card {
    position: relative; width: min(460px, 100%); padding: 30px 24px;
    border: 5px solid #d94747; border-radius: 24px; background: #fff8f1;
    box-shadow: 0 0 0 9px rgba(255, 255, 255, .85), 0 18px 55px rgba(0, 0, 0, .35);
    text-align: center; animation: warning-pop .22s ease-out, warning-flash .8s ease-in-out infinite alternate;
  }
  @keyframes warning-pop { from { opacity: 0; transform: scale(.8); } to { opacity: 1; transform: scale(1); } }
  @keyframes warning-flash { to { border-color: #ff9a45; box-shadow: 0 0 0 9px rgba(255, 255, 255, .85), 0 0 28px rgba(255, 90, 50, .45); } }
  .warning-icon { margin: 0; font-size: 56px; line-height: 1.1; }
  .warning-card h2 { margin: 10px 0 7px; color: #a52c2c; font-size: 27px; }
  .warning-message { margin: 0; color: #633d36; font-size: 17px; font-weight: 800; line-height: 1.6; }
  .warning-dismiss { margin-top: 17px; color: #fff; background: #c94848; }
  .warning-audio-note { margin: 10px 0 0; color: #8a7169; font-size: 12px; }
  details { margin-top: 12px; padding: 11px 13px; border-radius: 13px; background: #fff8e9; }
  summary { cursor: pointer; font-weight: 800; }
  .answer { margin: 10px 0 0; color: #645875; line-height: 1.7; }
  .hidden { display: none !important; }
  @media (max-width: 700px) {
    .app { padding: 10px; }
    .hero { padding: 15px; gap: 12px; }
    .hero-badge { flex-basis: 58px; height: 58px; font-size: 35px; }
    .airport-decor { display: none; }
    .music-control { margin-left: 0; padding: 8px 10px; font-size: 12px; }
    .learning-brief { padding: 13px; }
    .learning-brief-grid { grid-template-columns: 1fr; }
    .learning-brief-stamp { font-size: 10px; }
    .suitcase-options { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 7px; }
    .destination-options { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 7px; }
    .destination-option { padding: 8px 6px; }
    .suitcase-option { padding: 8px 4px; font-size: 12px; }
    .suitcase-option-art { width: 62px; height: 48px; }
    .passport-actions { flex-direction: column-reverse; }
    .game-grid { grid-template-columns: 1fr; }
    .panel { padding: 14px; }
  }
</style>
</head>
<body>
<main class="app">
  <header class="hero">
    <div class="hero-badge" aria-hidden="true">🧳</div>
    <div>
      <h1>꼬마 여행단의 짐 싸기 여행!</h1>
      <p>초등 4학년 2학기 수학, 소수의 덧셈과 뺄셈을 연습해요. ✈️</p>
    </div>
    <div class="airport-decor" aria-hidden="true">
      <span class="hero-plane">✈️</span>
      <div class="departure-board">GATE 03<strong>BOARDING</strong></div>
    </div>
    <button id="music-toggle" class="music-control" type="button" aria-pressed="true">
      🔊 음악 켜짐
    </button>
  </header>
  <p id="music-status" class="music-status" role="status">여행지를 골라 보세요.</p>

  <section id="suitcase-picker" class="panel">
    <h2>🧳 여행 캐리어를 골라요!</h2>
    <p class="hint">마음에 드는 캐리어와 여행지를 골라요.</p>
    <aside class="learning-brief" aria-labelledby="learning-brief-title">
      <div class="learning-brief-header">
        <div>
          <span class="learning-brief-kicker">✈️ 여행 준비 · 수학 놀이</span>
          <h3 id="learning-brief-title">이번 여행에서 뭘 해볼까요?</h3>
          <p class="learning-brief-intro">짐 무게를 소수로 더하고 빼서 목표 무게를 맞춰요. 계산을 적고 알맞은 짐을 찾아봐요.</p>
        </div>
        <span class="learning-brief-stamp">GRADE 4<br>MATH ADVENTURE</span>
      </div>
      <div class="learning-brief-grid">
        <section class="learning-brief-card" aria-labelledby="learning-goals-title">
          <h4 id="learning-goals-title">🎯 해볼 것</h4>
          <ul>
            <li>0.35kg + 1.25kg처럼 소수 무게를 더해요.</li>
            <li>짐 무게를 더해 목표와 맞는지 살펴봐요.</li>
          </ul>
        </section>
        <section class="learning-brief-card" aria-labelledby="learning-steps-title">
          <h4 id="learning-steps-title">🛫 이렇게 해요</h4>
          <ol>
            <li>캐리어와 여행지를 고르고 이름을 써요.</li>
            <li>난이도를 고르고 짐을 담아요.</li>
            <li>계산을 적고 무게가 맞는지 확인해요.</li>
          </ol>
        </section>
      </div>
    </aside>
    <div id="suitcase-options" class="suitcase-options"></div>
    <h2 class="destination-heading">✈️ 어디로 떠날까요?</h2>
    <div id="destination-options" class="destination-options"></div>
    <button id="start-journey" class="start-journey" disabled>
      캐리어와 여행지를 먼저 골라요
    </button>
  </section>

  <section id="passport-screen" class="panel hidden" aria-labelledby="passport-heading">
    <h2 id="passport-heading">🛂 여권 만들기</h2>
    <p class="hint">여권에 쓸 이름을 적어요.</p>
    <div class="passport-card">
      <form id="passport-form">
        <div class="passport-stamp" aria-live="polite">
          <strong id="passport-name-preview">여행자 이름</strong>
          <span>여행자</span>
        </div>
        <label class="passport-field" for="student-name">
          이름
          <input id="student-name" name="student-name" type="text" maxlength="40"
            autocomplete="name" placeholder="이름을 적어요" required>
        </label>
        <div class="passport-summary" aria-label="여행 정보">
          <span id="passport-suitcase"></span>
          <span id="passport-destination"></span>
        </div>
        <div class="passport-actions">
          <button id="passport-back" class="passport-back" type="button">돌아가기</button>
          <button class="passport-submit" type="submit">출발하기 ✈️</button>
        </div>
      </form>
    </div>
  </section>

  <div id="game-screen" class="hidden">
  <section class="traveler-banner" aria-label="여행자 정보">
    <div class="traveler-banner-copy">
      <strong id="traveler-welcome">여행자</strong>
      <span id="traveler-mission">짐을 골라 담아 봐요!</span>
    </div>
    <div class="traveler-badge" aria-hidden="true">🧳</div>
  </section>
  <section class="panel">
    <div class="target-row">
      <div>
        <strong>무게 맞추기</strong>
        <div class="mode-buttons" style="margin-top:9px">
          <button id="challenge-mode" class="active" onclick="setMode('challenge')">🎯 문제 풀기</button>
          <button id="custom-mode" onclick="setMode('custom')">✏️ 내 목표 정해보기</button>
        </div>
        <div id="difficulty-controls" class="difficulty-controls" role="group" aria-label="문제 난이도">
          <strong>난이도</strong>
          <button type="button" data-difficulty="easy" onclick="setDifficulty('easy')" aria-pressed="false">쉬움</button>
          <button type="button" data-difficulty="normal" class="active" onclick="setDifficulty('normal')" aria-pressed="true">보통</button>
          <button type="button" data-difficulty="challenge" onclick="setDifficulty('challenge')" aria-pressed="false">도전</button>
          <small id="difficulty-description">정수 kg로 맞추기</small>
        </div>
      </div>
      <div id="custom-setting" class="target-setting hidden">
        <label for="custom-target">맞출 무게</label>
        <input id="custom-target" type="number" min="0" max="15" step="0.01" value="5.00">
        <span>kg</span>
      </div>
      <button id="new-problem" class="new-problem" onclick="newChallenge()">🎲 새 문제</button>
    </div>
    <p id="problem-copy" class="problem-copy"></p>
    <p id="destination-banner" class="destination-banner"></p>
  </section>

  <div class="game-grid">
    <section class="panel">
      <h2>🎒 짐이 지나가는 벨트</h2>
      <p class="hint">짐을 끌거나 ‘+ 담기’를 눌러요. 같은 짐은 2개까지 담을 수 있어요.</p>
      <div id="item-grid" class="conveyor-window">
        <div id="conveyor-track" class="conveyor-track"></div>
        <div class="conveyor-belt" aria-hidden="true"></div>
      </div>
    </section>

    <section class="panel">
      <h2>🧳 <span id="selected-suitcase-name">내 캐리어</span></h2>
      <p class="hint">짐을 끌어 담아요. 필요 없는 짐은 빼도 돼요.</p>
      <label class="calculation-notes" for="calculation-notes">
        📝 내 계산 적어보기
        <textarea id="calculation-notes" rows="3" placeholder="예: 1.0 + 0.9 + 0.3" spellcheck="false"></textarea>
        <small>마음껏 적어도 돼요. 정답에는 쓰이지 않아요.</small>
      </label>
      <div id="suitcase-zone" class="suitcase-zone"
           ondragover="allowDrop(event)" ondragleave="leaveDrop(event)" ondrop="dropOnBag(event)">
        <div id="suitcase-visual" class="suitcase-visual">
        <svg class="suitcase-art" viewBox="0 0 240 155" role="img" aria-label="선택한 여행 캐리어 그림">
          <path id="suitcase-handle" d="M92 33V20c0-9 7-15 16-15h25c9 0 16 6 16 15v13h-12V21c0-3-2-5-5-5h-23c-3 0-5 2-5 5v12z" fill="#8067c7"/>
          <circle cx="48" cy="139" r="8" fill="#51486a"/>
          <circle cx="184" cy="139" r="8" fill="#51486a"/>
          <path id="suitcase-shell" d="M20 53Q20 42 32 39l82-17 84 17q12 3 12 14v68q0 12-12 14l-78 12-88-14q-12-2-12-14z" fill="#b9a5e5" stroke="#7059b4" stroke-width="4"/>
          <path id="suitcase-inside" d="M22 56l91 18 94-18v61l-94 16-91-16z" fill="#8f78cf" stroke="#7059b4" stroke-width="4"/>
          <path d="M113 74v59M52 62v63M174 63v61" stroke="#d8cdf2" stroke-width="4" stroke-linecap="round"/>
          <circle cx="39" cy="111" r="4" fill="#ffe08a"/><circle cx="190" cy="107" r="4" fill="#ffe08a"/>
          <path d="M110 91h10" stroke="#ffe08a" stroke-width="5" stroke-linecap="round"/>
          <g id="suitcase-lid">
            <path id="suitcase-lid-shape" d="M22 56l91 18 94-18-8-20-86-17-83 17z"
              fill="#d4c7f1" stroke="#7059b4" stroke-width="4" stroke-linejoin="round"/>
            <g id="suitcase-pattern"></g>
          </g>
        </svg>
        <p class="drop-hint">👇 여기에 짐을 놓아요</p>
        <div id="bag-items" class="bag-items"></div>
        </div>
      </div>
      <button class="clear-button" onclick="clearBag()">🧹 짐 모두 빼기</button>
    </section>
  </div>

  <section class="panel">
    <h2>⚖️ 무게를 확인해요</h2>
    <div class="stat" style="max-width:260px;margin:12px auto 0">
      <span class="stat-label">맞출 무게</span>
      <strong id="target-weight" class="stat-value">5.0 kg</strong>
    </div>
    <p id="feedback" class="feedback near" role="status">짐을 다 골랐나요? 무게를 확인해 봐요.</p>
    <button id="check-answer" class="check-answer-button" type="button" onclick="checkAnswer()">✅ 무게가 맞는지 보기</button>
    <details id="answer-box">
      <summary>💡 맞는 짐 조합 예시</summary>
      <p class="hint">아래는 한 가지 예시예요. 짐 개수는 달라도 전체 무게가 맞으면 정답이에요.</p>
      <p id="answer" class="answer"></p>
    </details>
  </section>
  </div>

  <div id="certificate-modal" class="certificate-modal hidden" role="dialog"
       aria-modal="true" aria-labelledby="certificate-title" onclick="closeCertificateFromBackdrop(event)">
    <section class="certificate">
      <button class="certificate-close" aria-label="수하물 확인서 닫기" onclick="closeCertificate()">×</button>
      <p class="certificate-ribbon">✦ 여행 준비 끝 ✦</p>
      <h3 id="certificate-title">내 수하물 확인서</h3>
      <p id="certificate-date" class="certificate-date"></p>
      <p id="certificate-destination" class="certificate-destination"></p>
      <p class="certificate-copy">내가 챙긴 짐</p>
      <ul id="packed-items" class="packed-items"></ul>
      <div class="certificate-total">
        <span>짐의 전체 무게</span>
        <strong id="certificate-weight"></strong>
      </div>
      <p class="certificate-signoff">신나는 여행을 떠나요! ✈️</p>
    </section>
  </div>
  <div id="check-modal" class="check-modal hidden" role="dialog"
       aria-modal="true" aria-labelledby="check-title">
    <section id="check-card" class="check-card">
      <p id="check-icon" class="check-icon" aria-hidden="true">🧮</p>
      <h2 id="check-title">무게 확인</h2>
      <p id="check-message" class="check-message"></p>
      <div class="check-actions">
        <button class="check-dismiss" type="button" onclick="closeCheckModal()">다시 해보기</button>
        <button id="view-certificate" class="check-certificate hidden" type="button" onclick="viewCertificate()">수하물 확인서 보기</button>
      </div>
    </section>
  </div>
  <div id="departure-modal" class="departure-modal hidden" role="dialog" aria-modal="true" aria-labelledby="departure-copy">
    <p class="departure-copy" id="departure-copy">여행을 떠나요! ✈️</p>
    <div class="airport-sun" aria-hidden="true"></div>
    <div class="airport-tower" aria-hidden="true"></div>
    <div class="runway" aria-hidden="true"></div>
    <div class="departure-plane" aria-hidden="true">✈️</div>
    <button class="departure-continue hidden" type="button" onclick="returnToStart()">여행 계속하기</button>
  </div>
  <div id="overweight-modal" class="warning-modal hidden" role="alertdialog"
       aria-modal="true" aria-labelledby="overweight-title" aria-describedby="overweight-message">
    <section class="warning-card">
      <p class="warning-icon" aria-hidden="true">🚨</p>
      <h2 id="overweight-title">앗, 목표보다 무거워요!</h2>
      <p id="overweight-message" class="warning-message">
        짐을 하나 빼 볼까요?
      </p>
      <button id="warning-dismiss" class="warning-dismiss" type="button">알겠어요</button>
      <p id="warning-audio-note" class="warning-audio-note"></p>
    </section>
  </div>
</main>

<script>
const ITEMS = __ITEM_DATA__;
const SUITCASES = [
  { name: "구름 탐험대", motif: "☁️", pattern: "clouds", main: "#b9a5e5", inside: "#8f78cf", lid: "#d4c7f1", accent: "#7059b4" },
  { name: "파도 여행자", motif: "🌊", pattern: "waves", main: "#7fc8e8", inside: "#529dbd", lid: "#b7e7f6", accent: "#28627b" },
  { name: "레몬 피크닉", motif: "🍋", pattern: "dots", main: "#f4cf67", inside: "#e5b944", lid: "#ffe9a4", accent: "#916a21" },
  { name: "딸기 별빛", motif: "⭐", pattern: "stars", main: "#f08ca4", inside: "#d86982", lid: "#ffc0cf", accent: "#8e3f58" },
  { name: "민트 정원", motif: "🌿", pattern: "leaves", main: "#87c9a7", inside: "#62a884", lid: "#c5efd8", accent: "#356d52" },
  { name: "밤하늘 탐험", motif: "🌙", pattern: "night", main: "#68759b", inside: "#4a5578", lid: "#a8b4db", accent: "#333a59" },
  { name: "코랄 선셋", motif: "🌞", pattern: "sunset", main: "#ff9278", inside: "#e7735e", lid: "#ffc2a8", accent: "#9b4b42" },
  { name: "숲속 친구들", motif: "🌲", pattern: "forest", main: "#91aa78", inside: "#698754", lid: "#c5d6a9", accent: "#435d3b" },
  { name: "실버 다이아", motif: "💎", pattern: "diamonds", main: "#b9c3cf", inside: "#9ba8b5", lid: "#e2e8ef", accent: "#59636e" },
  { name: "로즈 가든", motif: "🌸", pattern: "flowers", main: "#e6a3c7", inside: "#cc77a4", lid: "#f8d1e5", accent: "#8c4f72" },
  { name: "오렌지 사파리", motif: "🐾", pattern: "spots", main: "#ee9b56", inside: "#cf7634", lid: "#ffd29f", accent: "#87502a" },
  { name: "아이스 크리스털", motif: "❄️", pattern: "snow", main: "#91c9ef", inside: "#68a6d1", lid: "#cdeeff", accent: "#426d90" }
];
const DESTINATIONS = [
  { city: "도쿄", country: "일본", flag: "🇯🇵", icon: "🗼" },
  { city: "파리", country: "프랑스", flag: "🇫🇷", icon: "🥐" },
  { city: "런던", country: "영국", flag: "🇬🇧", icon: "🎡" },
  { city: "뉴욕", country: "미국", flag: "🇺🇸", icon: "🗽" },
  { city: "시드니", country: "호주", flag: "🇦🇺", icon: "🦘" },
  { city: "싱가포르", country: "싱가포르", flag: "🇸🇬", icon: "🦁" },
  { city: "로마", country: "이탈리아", flag: "🇮🇹", icon: "🏛️" },
  { city: "방콕", country: "태국", flag: "🇹🇭", icon: "🐘" },
  { city: "밴쿠버", country: "캐나다", flag: "🇨🇦", icon: "🍁" },
  { city: "카이로", country: "이집트", flag: "🇪🇬", icon: "🐫" }
];
const DESTINATION_MUSIC = [
  { tempo: 330, wave: "sine", melody: [76, 79, 83, 88, 83, 79, 81, 79], bass: [52, 59, 55, 59] },
  { tempo: 390, wave: "triangle", melody: [67, 71, 74, 79, 76, 74, 71, 69], bass: [43, 50, 47, 50] },
  { tempo: 420, wave: "sine", melody: [72, 76, 79, 76, 74, 77, 81, 77], bass: [48, 55, 52, 55] },
  { tempo: 280, wave: "triangle", melody: [60, 67, 72, 74, 72, 67, 64, 67], bass: [36, 43, 40, 43] },
  { tempo: 350, wave: "sine", melody: [69, 72, 76, 79, 76, 72, 74, 72], bass: [45, 52, 48, 52] },
  { tempo: 310, wave: "triangle", melody: [74, 78, 81, 86, 81, 78, 76, 78], bass: [50, 57, 54, 57] },
  { tempo: 370, wave: "sine", melody: [65, 69, 72, 77, 76, 72, 69, 67], bass: [41, 48, 45, 48] },
  { tempo: 300, wave: "triangle", melody: [62, 67, 71, 74, 71, 67, 69, 67], bass: [38, 45, 42, 45] },
  { tempo: 440, wave: "sine", melody: [71, 74, 78, 83, 78, 74, 76, 74], bass: [47, 54, 50, 54] },
  { tempo: 340, wave: "triangle", melody: [64, 67, 73, 76, 73, 67, 69, 67], bass: [40, 47, 43, 47] }
];
const SUITCASE_PATTERNS = {
  clouds: '<path d="M37 54q-10 0-10-8t9-9q4-12 16-8 7 2 8 9 10 0 10 8t-10 8z" fill="#fff" opacity=".8"/><path d="M132 45q-8 0-8-7t8-7q4-9 13-6 6 2 7 8 8 0 8 6t-8 6z" fill="#fff" opacity=".8"/>',
  waves: '<path d="M30 43q12-10 24 0t24 0m18 10q12-10 24 0t24 0m-85 8q12-10 24 0t24 0" fill="none" stroke="#eafaff" stroke-width="4" stroke-linecap="round"/>',
  dots: '<circle cx="48" cy="43" r="6" fill="#fff5c3"/><circle cx="84" cy="56" r="5" fill="#fff5c3"/><circle cx="123" cy="42" r="6" fill="#fff5c3"/><circle cx="164" cy="56" r="5" fill="#fff5c3"/>',
  stars: '<path d="m45 36 3 8 8 1-6 5 2 8-7-4-7 4 2-8-6-5 8-1zm67 9 3 7 7 1-5 5 1 7-6-4-6 4 1-7-5-5 7-1zm41-13 2 6 7 1-5 4 1 7-5-3-5 3 1-7-5-4 7-1z" fill="#fff2b0"/>',
  leaves: '<path d="M43 58q-4-18 17-25 2 20-17 25zm0 0q-17-2-19-19 17 1 19 19zm63-5q-4-18 17-25 2 20-17 25zm0 0q-17-2-19-19 17 1 19 19zm51 4q-4-18 17-25 2 20-17 25z" fill="#eaffd8"/><path d="M43 58l16-18m47 13 16-18m51 23 14-17" stroke="#4f8d69" stroke-width="2"/>',
  night: '<circle cx="48" cy="43" r="3" fill="#fff"/><circle cx="87" cy="58" r="2" fill="#fff"/><circle cx="124" cy="39" r="3" fill="#fff"/><circle cx="164" cy="55" r="2" fill="#fff"/><path d="M78 34a10 10 0 1 0 12 13 12 12 0 1 1-12-13z" fill="#ffe89a"/>',
  sunset: '<circle cx="133" cy="41" r="14" fill="#ffe7a0"/><path d="M117 42h32m-29 7h26m-20 7h14" stroke="#fff4d6" stroke-width="3" stroke-linecap="round"/>',
  forest: '<path d="m45 57 13-22 13 22zm54 0 13-22 13 22zm52 0 12-22 13 22z" fill="#e9f2cf"/><path d="M58 57v7m54-7v7m51-7v7" stroke="#526c42" stroke-width="3"/>',
  diamonds: '<path d="m52 34 12 13-12 13-12-13zm61 0 12 13-12 13-12-13zm51 0 12 13-12 13-12-13z" fill="none" stroke="#fff" stroke-width="4"/>',
  flowers: '<circle cx="55" cy="48" r="5" fill="#ffe88f"/><circle cx="55" cy="39" r="6" fill="#fff"/><circle cx="64" cy="48" r="6" fill="#fff"/><circle cx="55" cy="57" r="6" fill="#fff"/><circle cx="46" cy="48" r="6" fill="#fff"/><circle cx="128" cy="48" r="5" fill="#ffe88f"/><circle cx="128" cy="39" r="6" fill="#fff"/><circle cx="137" cy="48" r="6" fill="#fff"/><circle cx="128" cy="57" r="6" fill="#fff"/><circle cx="119" cy="48" r="6" fill="#fff"/>',
  spots: '<ellipse cx="46" cy="43" rx="8" ry="5" fill="#fff0d6"/><ellipse cx="82" cy="57" rx="7" ry="5" fill="#fff0d6"/><ellipse cx="123" cy="42" rx="8" ry="5" fill="#fff0d6"/><ellipse cx="164" cy="56" rx="7" ry="5" fill="#fff0d6"/>',
  snow: '<path d="M49 34v26m-11-20 22 14m0-14L38 54m71-20v26m-11-20 22 14m0-14-22 14m71-20v26m-11-20 22 14m0-14-22 14" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
};
const ITEM_ART = {
  book: '<path d="M18 21h28q7 0 7 7v40H25q-7 0-7-7z" fill="#ffd166" stroke="#7d5b29" stroke-width="4"/><path d="M82 21H54q-7 0-7 7v40h28q7 0 7-7z" fill="#ffe7a3" stroke="#7d5b29" stroke-width="4"/><path d="M27 33h14M60 33h14M27 43h14M60 43h14" stroke="#fff" stroke-width="4" stroke-linecap="round"/>',
  shirt: '<path d="M31 19l17-8 17 8 18 13-9 15-10-7v30H32V40l-10 7-9-15z" fill="#ff8fab" stroke="#843e5a" stroke-width="4" stroke-linejoin="round"/><path d="M40 14q8 13 16 0" fill="none" stroke="#fff" stroke-width="4"/>',
  pants: '<path d="M27 14h46l-4 60H50l-3-33-4 33H24z" fill="#69b7d8" stroke="#345f7a" stroke-width="4" stroke-linejoin="round"/><path d="M28 24h43" stroke="#d8f4ff" stroke-width="4"/>',
  shoes: '<path d="M17 51q12-1 19-16l12 6q6 13 22 15 11 2 12 13H18q-6-8-1-18z" fill="#8acb82" stroke="#456b48" stroke-width="4" stroke-linejoin="round"/><path d="M48 45l10 4m-16-9 10 5" stroke="#fff" stroke-width="4" stroke-linecap="round"/>',
  towel: '<rect x="20" y="18" width="60" height="48" rx="8" fill="#cdb4db" stroke="#705b7e" stroke-width="4"/><path d="M32 20v44m17-44v44m17-44v44" stroke="#fff" stroke-width="4" opacity=".8"/>',
  bottle: '<path d="M39 12h22v10l7 8v35q0 7-8 7H39q-8 0-8-7V30l8-8z" fill="#90dbf4" stroke="#47788a" stroke-width="4"/><path d="M40 12h20v8H40zM34 43h32" fill="#daf7ff" stroke="#47788a" stroke-width="3"/><path d="M46 51h9" stroke="#fff" stroke-width="4" stroke-linecap="round"/>',
  camera: '<rect x="16" y="25" width="68" height="43" rx="9" fill="#adb5bd" stroke="#515862" stroke-width="4"/><path d="M31 25l7-9h22l8 9" fill="#7e8791" stroke="#515862" stroke-width="4"/><circle cx="51" cy="47" r="15" fill="#4a5260" stroke="#fff" stroke-width="4"/><circle cx="51" cy="47" r="7" fill="#8ed8eb"/>',
  snack: '<path d="M28 15h44l-5 58H33z" fill="#ffc8a2" stroke="#9c6748" stroke-width="4" stroke-linejoin="round"/><path d="M28 22h45M34 64h36" stroke="#fff" stroke-width="4"/><circle cx="50" cy="43" r="11" fill="#ffcf56"/><path d="M48 37l3 5 5 1-4 4 1 5-5-3-5 3 1-5-4-4 5-1z" fill="#f28c45"/>',
  hat: '<path d="M24 50q3-27 28-29 22 1 27 29l-4 8H28z" fill="#f4a261" stroke="#895432" stroke-width="4"/><path d="M16 53q33-13 68 0-4 13-34 13-27 0-34-13z" fill="#ffca83" stroke="#895432" stroke-width="4"/><circle cx="51" cy="19" r="4" fill="#fff"/>',
  charger: '<rect x="28" y="26" width="45" height="43" rx="10" fill="#c3aed6" stroke="#6b5b79" stroke-width="4"/><path d="M40 26V15m20 11V15" stroke="#6b5b79" stroke-width="5" stroke-linecap="round"/><path d="M50 37l-7 12h9l-3 10 12-16h-9l4-6z" fill="#fff2a8"/>',
  umbrella: '<path d="M50 15Q20 17 13 48q18-13 37 0 19-13 37 0Q80 17 50 15z" fill="#90be6d" stroke="#4f7041" stroke-width="4"/><path d="M50 19v41q0 13 11 13 9 0 9-9" fill="none" stroke="#4f7041" stroke-width="5" stroke-linecap="round"/><path d="M50 20v29" stroke="#dff2c8" stroke-width="3"/>',
  backpack: '<path d="M30 35q0-24 21-24t21 24v37H30z" fill="#f4a261" stroke="#895432" stroke-width="4"/><path d="M25 42q-10 4-9 24v8h19V43m32 0q19 1 19 24v7H67" fill="none" stroke="#895432" stroke-width="5"/><rect x="37" y="43" width="28" height="20" rx="6" fill="#ffd08a" stroke="#895432" stroke-width="3"/><path d="M43 32h16" stroke="#fff" stroke-width="4" stroke-linecap="round"/>',
  coat: '<path d="M35 17l16-7 16 7 17 12-9 16-9-6v37H35V39l-9 6-9-16z" fill="#9db4d8" stroke="#4c5d7a" stroke-width="4" stroke-linejoin="round"/><path d="M51 12v63m-8-30 8 6 8-6" fill="none" stroke="#eaf3ff" stroke-width="4"/><circle cx="56" cy="35" r="2" fill="#4c5d7a"/><circle cx="56" cy="48" r="2" fill="#4c5d7a"/>',
  toiletry: '<rect x="18" y="28" width="66" height="42" rx="12" fill="#a8dadc" stroke="#47788a" stroke-width="4"/><path d="M27 29q3-15 24-15t24 15M24 39h54" fill="none" stroke="#47788a" stroke-width="4"/><path d="M43 51h20m-16 9h12" stroke="#fff" stroke-width="4" stroke-linecap="round"/>',
  pajamas: '<path d="M25 17l16-7 13 8 14-8 15 10-9 14-9-5v18H35V29l-9 5-9-13z" fill="#cdb4db" stroke="#705b7e" stroke-width="4" stroke-linejoin="round"/><path d="M35 48h39l-4 28H53l-3-17-4 17H31z" fill="#b9a2d0" stroke="#705b7e" stroke-width="4" stroke-linejoin="round"/>',
  tablet: '<rect x="23" y="10" width="56" height="66" rx="8" fill="#596273" stroke="#303744" stroke-width="4"/><rect x="29" y="17" width="44" height="51" rx="3" fill="#9be0ef"/><circle cx="51" cy="72" r="2" fill="#fff"/>',
  teddy: '<circle cx="31" cy="24" r="12" fill="#d9a679" stroke="#76543d" stroke-width="4"/><circle cx="71" cy="24" r="12" fill="#d9a679" stroke="#76543d" stroke-width="4"/><circle cx="51" cy="39" r="27" fill="#e8bd92" stroke="#76543d" stroke-width="4"/><ellipse cx="51" cy="48" rx="14" ry="10" fill="#f7e0c3"/><circle cx="42" cy="37" r="3" fill="#3c3028"/><circle cx="60" cy="37" r="3" fill="#3c3028"/><path d="M48 47q3-4 6 0-3 5-6 0z" fill="#79513a"/><path d="M32 63q19 17 38 0v13H32z" fill="#d9a679" stroke="#76543d" stroke-width="3"/>',
  headphones: '<path d="M23 48V37q0-29 28-29t28 29v11" fill="none" stroke="#514d63" stroke-width="8" stroke-linecap="round"/><rect x="15" y="41" width="19" height="29" rx="8" fill="#b8b8d1" stroke="#514d63" stroke-width="4"/><rect x="66" y="41" width="19" height="29" rx="8" fill="#b8b8d1" stroke="#514d63" stroke-width="4"/>',
  sunglasses: '<path d="M14 30h32l-3 24q-2 9-13 9T17 53zm40 0h32l-3 23q-2 10-13 10T57 54z" fill="#596273" stroke="#353b48" stroke-width="4" stroke-linejoin="round"/><path d="M46 37h8M14 30l-5-5m77 5 5-5" fill="none" stroke="#353b48" stroke-width="4" stroke-linecap="round"/><path d="M21 36h18m26 0h18" stroke="#a9e3f2" stroke-width="4"/>',
  socks: '<path d="M22 14h25v31q0 18-15 25H18q-7-4-2-11l14-12V14z" fill="#fff0d6" stroke="#746c79" stroke-width="4"/><path d="M53 14h25v31q0 18-15 25H49q-7-4-2-11l14-12V14z" fill="#ffd6a5" stroke="#746c79" stroke-width="4"/><path d="M22 27h25M53 27h25" stroke="#c58aa2" stroke-width="4"/>',
  shirt_dry: '<path d="M31 20l17-8 17 8 17 12-9 15-10-7v31H35V40l-10 7-9-15z" fill="#9bf6d5" stroke="#467e70" stroke-width="4" stroke-linejoin="round"/><path d="M40 14q10 13 16 0" fill="none" stroke="#fff" stroke-width="4"/>',
  shampoo: '<rect x="25" y="27" width="50" height="44" rx="10" fill="#caf0f8" stroke="#5a8d9a" stroke-width="4"/><rect x="38" y="16" width="24" height="14" rx="4" fill="#87c8d8" stroke="#5a8d9a" stroke-width="4"/><path d="M43 49h14m-14 9h14" stroke="#fff" stroke-width="4" stroke-linecap="round"/>',
  sunscreen: '<rect x="29" y="17" width="42" height="54" rx="7" fill="#ffe066" stroke="#9a7631" stroke-width="4"/><rect x="39" y="9" width="22" height="11" rx="3" fill="#fff4a8" stroke="#9a7631" stroke-width="4"/><circle cx="50" cy="48" r="10" fill="#ff9f43"/><path d="M50 34v28M36 48h28" stroke="#fff" stroke-width="3"/>',
  washbag: '<rect x="18" y="27" width="64" height="43" rx="12" fill="#e4c1f9" stroke="#7c6591" stroke-width="4"/><path d="M34 27q5-16 16-16t16 16" fill="none" stroke="#7c6591" stroke-width="5"/><circle cx="50" cy="48" r="7" fill="#fff"/><path d="M50 44v8m-4-4h8" stroke="#b070c7" stroke-width="3"/>',
  passport: '<rect x="22" y="12" width="56" height="58" rx="8" fill="#6da5d9" stroke="#3e668b" stroke-width="4"/><circle cx="50" cy="39" r="13" fill="none" stroke="#fff" stroke-width="3"/><path d="M37 39h26M50 26q8 13 0 26M50 26q-8 13 0 26" fill="none" stroke="#fff" stroke-width="2"/><text x="50" y="64" text-anchor="middle" fill="#fff" font-size="8" font-weight="900">여권</text>',
  notebook: '<rect x="20" y="15" width="60" height="54" rx="5" fill="#caffbf" stroke="#5d7f57" stroke-width="4"/><path d="M32 15v54M40 28h27M40 39h27M40 50h19" stroke="#7a9c73" stroke-width="3"/><circle cx="26" cy="28" r="2" fill="#5d7f57"/>',
  sandwich: '<path d="M17 54q33-43 66 0l-8 14H25z" fill="#ffc9c9" stroke="#96624e" stroke-width="4" stroke-linejoin="round"/><path d="M25 54q25-27 50 0" fill="#fff1b8" stroke="#96624e" stroke-width="3"/><path d="M33 49l12 8m10-14 12 12" stroke="#77a85b" stroke-width="4"/>',
  apple: '<path d="M50 28q-16-15-30 1-9 15 7 35 10 11 23 5 13 6 23-5 16-20 7-35-14-16-30-1z" fill="#ff6b6b" stroke="#9a4141" stroke-width="4"/><path d="M50 29q2-13 14-16" fill="none" stroke="#6b4d31" stroke-width="5" stroke-linecap="round"/><path d="M61 16q10-7 17 3-10 7-17-3z" fill="#76b852" stroke="#4e7739" stroke-width="3"/>',
  fan: '<circle cx="50" cy="44" r="18" fill="#bde0fe" stroke="#5a7790" stroke-width="4"/><circle cx="50" cy="44" r="5" fill="#fff" stroke="#5a7790" stroke-width="3"/><path d="M50 26q16 2 6 13-11 1-6-13zm17 24q-5 15-15 1 5-10 15-1zm-34 0q-15-6-5-16 9 6 5 16z" fill="#7ba7d9"/><path d="M50 62v12h21" stroke="#5a7790" stroke-width="5" stroke-linecap="round"/>',
  beachball: '<circle cx="50" cy="44" r="28" fill="#fff5d6" stroke="#8a6d55" stroke-width="4"/><path d="M50 16q-14 14 0 28 14-14 0-28zM22 44q14-14 28 0-14 14-28 0zm56 0Q64 30 50 44q14 14 28 0z" fill="#ff9f68"/><path d="M50 72q-18 0-18-10" fill="none" stroke="#70b7d8" stroke-width="8"/>',
  guidebook: '<rect x="18" y="16" width="64" height="56" rx="6" fill="#bdb2ff" stroke="#655f91" stroke-width="4"/><path d="M50 16v56M28 28h14M28 38h14M58 28h14M58 38h14" stroke="#fff" stroke-width="3"/><circle cx="50" cy="57" r="7" fill="#f6c85f"/>',
  swimwear: '<path d="M28 18h44l-5 25H33z" fill="#ffafcc" stroke="#a45c78" stroke-width="4"/><path d="M33 43h34l-8 30H41z" fill="#ff7fab" stroke="#a45c78" stroke-width="4"/><path d="M50 43v30" stroke="#ffd6e6" stroke-width="3"/>',
  flask: '<path d="M38 14h24v9l8 10v31q0 8-8 8H38q-8 0-8-8V33l8-10z" fill="#a0c4ff" stroke="#5c7394" stroke-width="4"/><rect x="36" y="8" width="28" height="10" rx="4" fill="#6f8ba9" stroke="#4d6078" stroke-width="3"/><path d="M30 48h40" stroke="#fff" stroke-width="4"/>',
  firstaid: '<rect x="16" y="23" width="68" height="48" rx="9" fill="#fff" stroke="#c56b7c" stroke-width="4"/><rect x="39" y="14" width="22" height="12" rx="4" fill="#ffb3c1" stroke="#c56b7c" stroke-width="3"/><path d="M50 34v25M38 46h24" stroke="#f04f67" stroke-width="9"/>',
  powerbank: '<rect x="20" y="20" width="60" height="43" rx="8" fill="#b9fbc0" stroke="#5d8c67" stroke-width="4"/><circle cx="68" cy="42" r="5" fill="#fff"/><path d="M28 50h22" stroke="#6b9e76" stroke-width="4" stroke-linecap="round"/>',
  earbuds: '<path d="M31 43V26q0-13 10-13t10 13v17" fill="none" stroke="#7b6da8" stroke-width="5"/><rect x="22" y="38" width="18" height="28" rx="9" fill="#c5b9ff" stroke="#7b6da8" stroke-width="4"/><rect x="62" y="38" width="18" height="28" rx="9" fill="#c5b9ff" stroke="#7b6da8" stroke-width="4"/><path d="M40 57h20" stroke="#7b6da8" stroke-width="4" stroke-linecap="round"/>',
  watch: '<rect x="39" y="25" width="22" height="30" rx="7" fill="#a5d8ff" stroke="#55758d" stroke-width="4"/><path d="M43 25V12h14v13m-14 30v15h14V55" fill="#d9efff" stroke="#55758d" stroke-width="4"/><path d="M50 34v10l7 4" stroke="#55758d" stroke-width="3" stroke-linecap="round"/>',
  keys: '<circle cx="31" cy="42" r="15" fill="#d8d8d8" stroke="#777" stroke-width="4"/><circle cx="31" cy="42" r="6" fill="#fff" stroke="#777" stroke-width="3"/><path d="M44 42h34v10H67v10H57V52H44z" fill="#d8d8d8" stroke="#777" stroke-width="4" stroke-linejoin="round"/>',
  slippers: '<path d="M12 47q10-10 27-7 12 2 15 14-4 10-25 10H16q-9-3-4-17zm74 0q-10-10-27-7-12 2-15 14 4 10 25 10h13q9-3 4-17z" fill="#ffddd2" stroke="#a97868" stroke-width="4"/>',
  gloves: '<path d="M24 55V22q0-9 8-9t8 9v18-27q0-8 7-8t7 8v27-20q0-8 7-8t7 8v26-17q0-7 6-7t6 7v27q0 18-20 18H38q-14 0-14-16z" fill="#cce3de" stroke="#64847f" stroke-width="4"/>',
  map: '<path d="M12 22l25-8 26 8 25-8v48l-25 8-26-8-25 8z" fill="#fff1a8" stroke="#8a7a49" stroke-width="4"/><path d="M37 14v48m26-40v48" stroke="#fff" stroke-width="3"/><path d="M57 30q-10 12 0 23 10-11 0-23z" fill="#e56b6b"/>',
  perfume: '<rect x="35" y="29" width="30" height="43" rx="7" fill="#d0bdf4" stroke="#79659a" stroke-width="4"/><rect x="41" y="19" width="18" height="12" rx="3" fill="#fff" stroke="#79659a" stroke-width="4"/><path d="M50 36v28m-10-18h20" stroke="#fff" stroke-width="3"/>',
  scarf: '<path d="M27 15q23 13 46 0l-5 30-18 10-18-10z" fill="#fec89a" stroke="#9d6b48" stroke-width="4"/><path d="M32 45l-5 27h16l7-27zm24 10 7 27h16l-13-34z" fill="#ffb77a" stroke="#9d6b48" stroke-width="4"/>',
  raincoat: '<path d="M34 17l16-8 16 8 17 13-10 16-10-7v38H37V39l-10 7-10-16z" fill="#99d98c" stroke="#557c50" stroke-width="4" stroke-linejoin="round"/><path d="M50 10v67M42 38l8 7 8-7" fill="none" stroke="#dff5d5" stroke-width="4"/>',
  binoculars: '<rect x="15" y="30" width="30" height="40" rx="10" fill="#7ea6d8" stroke="#46617f" stroke-width="4"/><rect x="55" y="30" width="30" height="40" rx="10" fill="#7ea6d8" stroke="#46617f" stroke-width="4"/><circle cx="30" cy="50" r="9" fill="#32485d"/><circle cx="70" cy="50" r="9" fill="#32485d"/><path d="M45 42h10" stroke="#46617f" stroke-width="6"/>',
  tent: '<path d="M12 69 48 15q3-5 6 0l34 54z" fill="#f4a261" stroke="#895432" stroke-width="4" stroke-linejoin="round"/><path d="M50 17v52M50 69 34 43" stroke="#fff1d2" stroke-width="4"/><path d="M12 69h76" stroke="#895432" stroke-width="5" stroke-linecap="round"/>',
  sleeping_bag: '<path d="M31 13q20-8 39 3l9 48q-1 12-14 13H35q-13-2-13-14z" fill="#b9a5e5" stroke="#7059b4" stroke-width="4"/><path d="M27 48h47M34 22l6 9m25-8-7 9" stroke="#fff" stroke-width="4" stroke-linecap="round"/>',
  folding_chair: '<path d="m31 17 38 51m-38 0 38-51M23 32h53l-5 20H28z" fill="#7fc8e8" stroke="#28627b" stroke-width="4" stroke-linejoin="round"/><path d="m30 52-9 22m49-22 9 22" stroke="#28627b" stroke-width="5" stroke-linecap="round"/>',
  camping_gear: '<path d="M22 39q0-12 12-12h32q12 0 12 12v26q0 10-11 10H33q-11 0-11-10z" fill="#e6a56c" stroke="#895432" stroke-width="4"/><path d="M37 28q2-14 13-14t13 14M22 46h56M36 42v25m28-25v25" fill="none" stroke="#895432" stroke-width="4" stroke-linecap="round"/><rect x="44" y="46" width="12" height="12" rx="3" fill="#fff1d2" stroke="#895432" stroke-width="3"/>',
  travel_car_seat: '<path d="M36 10q16-2 23 14l6 19q4 10 17 17 7 4 4 12H31q-15-2-13-16l4-29q2-16 14-17z" fill="#8fafd9" stroke="#4f688d" stroke-width="4" stroke-linejoin="round"/><path d="M37 20q9-1 13 10l6 17q3 7 12 13H34q-7-2-6-10l4-23q1-6 5-7z" fill="#dce8f5" stroke="#4f688d" stroke-width="3" stroke-linejoin="round"/><path d="m40 25 22 27m-9-11 12-7" fill="none" stroke="#4f688d" stroke-width="4" stroke-linecap="round"/><rect x="50" y="48" width="10" height="11" rx="3" fill="#f3c86a" stroke="#4f688d" stroke-width="3"/>'
};

let mode = "challenge";
let difficulty = "normal";
let currentChallenge = generateChallenge(difficulty);
let bag = [];
let dragging = null;
let selectedSuitcase = null;
let selectedDestination = null;
let studentName = "";
let wasOverweight = false;
let overweightTimer = null;
let conveyorPointerId = null;
let conveyorStartX = 0;
let conveyorStartOffset = 0;
let musicEnabled = true;
let audioContext = null;
let musicMaster = null;
let musicTimer = null;
let musicStep = 0;
let takeoffSoundError = "";

function weightText(hundredths) {
  const formatted = (hundredths / 100).toFixed(2).replace(/(\.\d)0$/, "$1");
  return `${formatted} kg`;
}

function targetWeightText(hundredths) {
  if (mode === "challenge" && difficulty === "easy") return `${hundredths / 100} kg`;
  if (mode === "challenge" && difficulty === "challenge") {
    return `${(hundredths / 100).toFixed(2)} kg`;
  }
  return weightText(hundredths);
}

function randomSample(items, count) {
  if (items.length < count) throw new Error("미션을 만들 수 있는 짐이 부족합니다.");
  const shuffled = items.slice();
  for (let index = shuffled.length - 1; index > 0; index -= 1) {
    const swapIndex = Math.floor(Math.random() * (index + 1));
    [shuffled[index], shuffled[swapIndex]] = [shuffled[swapIndex], shuffled[index]];
  }
  return shuffled.slice(0, count);
}

function generateChallenge(level, previousTarget = null) {
  const availableItems = Object.entries(ITEMS);
  const tenthsItems = availableItems.filter(([, item]) => item.weight % 10 === 0);
  const hundredthsItems = availableItems.filter(([, item]) => item.weight % 10 !== 0);
  if (!["easy", "normal", "challenge"].includes(level)) {
    throw new Error(`알 수 없는 미션 난이도입니다: ${level}`);
  }

  const tenthsSlots = tenthsItems.flatMap(item => [item, item]);
  const hundredthsSlots = hundredthsItems.flatMap(item => [item, item]);
  for (let attempt = 0; attempt < 1000; attempt += 1) {
    const itemCount = 3 + Math.floor(Math.random() * 5);
    const hundredthsCount = level === "easy"
      ? 0
      : level === "normal"
        ? Math.ceil(itemCount / 2)
        : Math.ceil(itemCount * 0.8);
    const tenthsCount = itemCount - hundredthsCount;
    const selectedItems = level === "easy"
      ? randomSample(tenthsSlots, itemCount)
      : [
          ...randomSample(tenthsSlots, tenthsCount),
          ...randomSample(hundredthsSlots, hundredthsCount)
        ];
    const target = selectedItems.reduce((sum, [, item]) => sum + item.weight, 0);
    const hasExpectedPrecision = level === "easy"
      ? target % 100 === 0
      : level === "normal"
        ? target % 10 === 0
        : target % 10 !== 0 || target === 1500;
    if (
      target > 0 &&
      target <= 1500 &&
      target !== previousTarget &&
      hasExpectedPrecision
    ) {
      return { target, items: selectedItems.map(([id]) => id) };
    }
  }
  throw new Error("15kg 이하의 새 문제를 만들 수 없습니다.");
}

function itemImage(id) {
  const art = ITEM_ART[id] || `
    <rect x="17" y="20" width="66" height="49" rx="12" fill="${ITEMS[id].color}" stroke="#5f5a70" stroke-width="4"/>
    <circle cx="50" cy="44" r="11" fill="#fff" opacity=".8"/>
    <path d="M50 36v16m-8-8h16" stroke="#7d6f91" stroke-width="4" stroke-linecap="round"/>
  `;
  return `<svg viewBox="0 0 100 82" role="img" aria-label="${ITEMS[id].name} 그림">${art}</svg>`;
}

function renderSuitcaseOptions() {
  document.getElementById("suitcase-options").innerHTML = SUITCASES.map((suitcase, index) => `
    <button type="button" class="suitcase-option${selectedSuitcase === index ? " selected" : ""}"
      data-suitcase-index="${index}" aria-pressed="${selectedSuitcase === index}">
      <span class="suitcase-option-art">
        <svg viewBox="0 0 100 70" aria-hidden="true">
          <path d="M37 20v-6q0-7 7-7h12q7 0 7 7v6" fill="none" stroke="${suitcase.accent}" stroke-width="5"/>
          <rect x="17" y="18" width="66" height="45" rx="9" fill="${suitcase.main}" stroke="${suitcase.accent}" stroke-width="4"/>
          <path d="M50 20v41" stroke="${suitcase.lid}" stroke-width="4"/>
          <circle cx="30" cy="64" r="4" fill="${suitcase.accent}"/><circle cx="70" cy="64" r="4" fill="${suitcase.accent}"/>
        </svg>
        <span class="suitcase-motif">${suitcase.motif}</span>
      </span>
      <span>${suitcase.name}</span>
    </button>
  `).join("");
}

function renderDestinationOptions() {
  document.getElementById("destination-options").innerHTML = DESTINATIONS.map((destination, index) => `
    <button type="button" class="destination-option${selectedDestination === index ? " selected" : ""}"
      data-destination-index="${index}" aria-pressed="${selectedDestination === index}">
      <span class="destination-flag">${destination.flag}</span>
      <span><span class="destination-name">${destination.icon} ${destination.city}</span>
        <span class="destination-country">${destination.country}</span></span>
    </button>
  `).join("");
}

function updateStartButton() {
  const startButton = document.getElementById("start-journey");
  const ready = selectedSuitcase !== null && selectedDestination !== null;
  startButton.disabled = !ready;
  startButton.textContent = ready
    ? `${DESTINATIONS[selectedDestination].city} 여행 시작 ✈️`
    : selectedSuitcase === null ? "캐리어를 먼저 골라요" : "여행지를 골라요";
}

function playOverweightAlarm() {
  const AudioContextType = window.AudioContext || window.webkitAudioContext;
  if (!AudioContextType) {
    document.getElementById("warning-audio-note").textContent =
      "경고 소리를 낼 수 없어요.";
    return;
  }
  if (!audioContext) audioContext = new AudioContextType();
  audioContext.resume().then(() => {
    if (!wasOverweight) return;
    const now = audioContext.currentTime;
    for (let pulse = 0; pulse < 3; pulse += 1) {
      const startAt = now + pulse * 0.28;
      const oscillator = audioContext.createOscillator();
      const volume = audioContext.createGain();
      oscillator.type = "square";
      oscillator.frequency.value = pulse === 1 ? 620 : 760;
      volume.gain.setValueAtTime(0.0001, startAt);
      volume.gain.exponentialRampToValueAtTime(0.12, startAt + 0.015);
      volume.gain.exponentialRampToValueAtTime(0.0001, startAt + 0.16);
      oscillator.connect(volume);
      volume.connect(audioContext.destination);
      oscillator.start(startAt);
      oscillator.stop(startAt + 0.18);
    }
  }, () => {
    document.getElementById("warning-audio-note").textContent =
      "경고 소리를 낼 수 없어요.";
  });
}

function playTakeoffSound(delay = 0.7) {
  takeoffSoundError = "";
  const AudioContextType = window.AudioContext || window.webkitAudioContext;
  if (!AudioContextType) {
    takeoffSoundError = " (소리는 재생되지 않아요)";
    return;
  }
  if (!audioContext) audioContext = new AudioContextType();

  audioContext.resume().then(() => {
    const duration = 3.8;
    const startAt = audioContext.currentTime + delay;
    const buffer = audioContext.createBuffer(
      1,
      Math.ceil(audioContext.sampleRate * duration),
      audioContext.sampleRate
    );
    const samples = buffer.getChannelData(0);
    for (let index = 0; index < samples.length; index += 1) {
      samples[index] = Math.random() * 2 - 1;
    }

    const source = audioContext.createBufferSource();
    const filter = audioContext.createBiquadFilter();
    const volume = audioContext.createGain();
    source.buffer = buffer;
    filter.type = "lowpass";
    filter.frequency.setValueAtTime(400, startAt);
    filter.frequency.exponentialRampToValueAtTime(1800, startAt + 1.4);
    filter.frequency.exponentialRampToValueAtTime(300, startAt + duration);
    volume.gain.setValueAtTime(0.0001, startAt);
    volume.gain.exponentialRampToValueAtTime(0.16, startAt + 0.55);
    volume.gain.exponentialRampToValueAtTime(0.0001, startAt + duration);
    source.connect(filter);
    filter.connect(volume);
    volume.connect(audioContext.destination);
    source.start(startAt);
    source.stop(startAt + duration);
  }, () => {
    takeoffSoundError = " (소리를 재생하지 못했어요)";
    if (!document.getElementById("departure-modal").classList.contains("hidden")) {
      document.getElementById("departure-copy").textContent += takeoffSoundError;
    }
  });
}

function closeOverweightWarning() {
  document.getElementById("overweight-modal").classList.add("hidden");
  if (overweightTimer !== null) window.clearTimeout(overweightTimer);
  overweightTimer = null;
}

function showOverweightWarning() {
  const warning = document.getElementById("overweight-modal");
  document.getElementById("warning-audio-note").textContent = "";
  warning.classList.remove("hidden");
  if (overweightTimer !== null) window.clearTimeout(overweightTimer);
  overweightTimer = window.setTimeout(closeOverweightWarning, 3000);
  playOverweightAlarm();
}

function playMusicNote(midiNote, startAt, duration, waveform, volume) {
  const oscillator = audioContext.createOscillator();
  const envelope = audioContext.createGain();
  oscillator.type = waveform;
  oscillator.frequency.value = 440 * Math.pow(2, (midiNote - 69) / 12);
  envelope.gain.setValueAtTime(0.0001, startAt);
  envelope.gain.exponentialRampToValueAtTime(volume, startAt + 0.025);
  envelope.gain.exponentialRampToValueAtTime(0.0001, startAt + duration);
  oscillator.connect(envelope);
  envelope.connect(musicMaster);
  oscillator.start(startAt);
  oscillator.stop(startAt + duration + 0.03);
}

function playMusicStep() {
  if (!musicEnabled || selectedDestination === null || !audioContext || audioContext.state !== "running") return;
  const tune = DESTINATION_MUSIC[selectedDestination];
  const step = musicStep++;
  const beatLength = tune.tempo / 1000;
  const startAt = audioContext.currentTime + 0.03;
  playMusicNote(tune.melody[step % tune.melody.length], startAt, beatLength * 0.72, tune.wave, 0.24);
  if (step % 4 === 0) {
    const bassIndex = Math.floor(step / 4) % tune.bass.length;
    playMusicNote(tune.bass[bassIndex], startAt, beatLength * 2.8, "sine", 0.32);
  }
}

function startDestinationMusic() {
  if (!musicEnabled || selectedDestination === null) return;
  const AudioContextType = window.AudioContext || window.webkitAudioContext;
  if (!AudioContextType) {
    document.getElementById("music-status").textContent =
      "여행 음악을 틀 수 없어요.";
    return;
  }
  if (!audioContext) {
    audioContext = new AudioContextType();
    musicMaster = audioContext.createGain();
    musicMaster.gain.value = 0.07;
    musicMaster.connect(audioContext.destination);
  }
  if (musicTimer !== null) window.clearInterval(musicTimer);
  musicTimer = null;
  musicStep = 0;
  const destination = selectedDestination;
  audioContext.resume().then(() => {
    if (!musicEnabled || selectedDestination !== destination) return;
    document.getElementById("music-status").textContent =
      `${DESTINATIONS[destination].flag} ${DESTINATIONS[destination].city}에서 음악이 나와요.`;
    playMusicStep();
    musicTimer = window.setInterval(playMusicStep, DESTINATION_MUSIC[destination].tempo);
  }, () => {
    document.getElementById("music-status").textContent =
      "음악을 틀 수 없어요.";
  });
}

function toggleMusic() {
  musicEnabled = !musicEnabled;
  const button = document.getElementById("music-toggle");
  button.setAttribute("aria-pressed", String(musicEnabled));
  button.textContent = musicEnabled ? "🔊 음악 켜짐" : "🔇 음악 꺼짐";
  if (!musicEnabled) {
    if (musicTimer !== null) window.clearInterval(musicTimer);
    musicTimer = null;
    if (musicMaster && audioContext) {
      musicMaster.gain.setTargetAtTime(0.0001, audioContext.currentTime, 0.04);
    }
    document.getElementById("music-status").textContent = "음악 꺼짐";
    return;
  }
  if (musicMaster && audioContext) {
    musicMaster.gain.setTargetAtTime(0.07, audioContext.currentTime, 0.04);
  }
  if (selectedDestination === null) {
    document.getElementById("music-status").textContent = "여행지를 골라 보세요.";
  } else {
    startDestinationMusic();
  }
}

function updateSuitcaseArtwork() {
  const suitcase = SUITCASES[selectedSuitcase ?? 0];
  document.getElementById("suitcase-handle").setAttribute("fill", suitcase.accent);
  document.getElementById("suitcase-shell").setAttribute("fill", suitcase.main);
  document.getElementById("suitcase-shell").setAttribute("stroke", suitcase.accent);
  document.getElementById("suitcase-inside").setAttribute("fill", suitcase.inside);
  document.getElementById("suitcase-inside").setAttribute("stroke", suitcase.accent);
  document.getElementById("suitcase-lid-shape").setAttribute("fill", suitcase.lid);
  document.getElementById("suitcase-lid-shape").setAttribute("stroke", suitcase.accent);
  document.getElementById("suitcase-pattern").innerHTML = SUITCASE_PATTERNS[suitcase.pattern];
  document.getElementById("selected-suitcase-name").textContent = suitcase.name;
}

function selectSuitcase(index) {
  selectedSuitcase = index;
  renderSuitcaseOptions();
  updateSuitcaseArtwork();
  updateStartButton();
}

function selectDestination(index) {
  selectedDestination = index;
  renderDestinationOptions();
  updateStartButton();
  startDestinationMusic();
}

function startJourney() {
  if (selectedSuitcase === null || selectedDestination === null) return;
  document.getElementById("suitcase-picker").classList.add("hidden");
  document.getElementById("passport-suitcase").textContent =
    `🧳 캐리어: ${SUITCASES[selectedSuitcase].name}`;
  document.getElementById("passport-destination").textContent =
    `✈️ 여행지: ${DESTINATIONS[selectedDestination].city}, ${DESTINATIONS[selectedDestination].country}`;
  document.getElementById("passport-screen").classList.remove("hidden");
  document.getElementById("student-name").focus();
}

function startPacking(event) {
  event.preventDefault();
  const nameInput = document.getElementById("student-name");
  studentName = nameInput.value.trim();
  if (!studentName) {
    nameInput.setCustomValidity("이름을 적어 주세요.");
    nameInput.reportValidity();
    return;
  }
  nameInput.setCustomValidity("");
  document.getElementById("traveler-welcome").textContent =
    `✨ ${studentName} 친구, 출발해요!`;
  document.getElementById("traveler-mission").textContent = "짐을 골라 담아 봐요!";
  document.getElementById("passport-screen").classList.add("hidden");
  document.getElementById("game-screen").classList.remove("hidden");
  draw();
}

function returnToSelection() {
  document.getElementById("passport-screen").classList.add("hidden");
  document.getElementById("suitcase-picker").classList.remove("hidden");
}

function closeCertificate(startDeparture = true) {
  const modal = document.getElementById("certificate-modal");
  if (modal.classList.contains("hidden")) return;
  const certificate = modal.querySelector(".certificate");
  if (certificate.classList.contains("folding")) return;
  if (!startDeparture) {
    modal.classList.add("hidden");
    certificate.classList.remove("folding");
    return;
  }
  playTakeoffSound();
  certificate.classList.remove("folding");
  void certificate.offsetWidth;
  certificate.classList.add("folding");
  window.setTimeout(() => {
    modal.classList.add("hidden");
    certificate.classList.remove("folding");
    showDeparture();
  }, 1350);
}

function closeCertificateFromBackdrop(event) {
  if (event.target === event.currentTarget) closeCertificate();
}

function showDeparture() {
  const departure = document.getElementById("departure-modal");
  const continueButton = departure.querySelector(".departure-continue");
  departure.classList.remove("hidden");
  departure.classList.remove("departing", "ready");
  continueButton.classList.add("hidden");
  void departure.offsetWidth;
  departure.classList.add("departing");
  document.getElementById("departure-copy").textContent =
    `${studentName} 친구, 여행을 떠나요! ✈️${takeoffSoundError}`;
  window.setTimeout(() => {
    departure.classList.remove("departing");
    continueButton.classList.remove("hidden");
    departure.classList.add("ready");
    continueButton.focus();
  }, 840);
}

function returnToStart() {
  const departure = document.getElementById("departure-modal");
  departure.classList.add("hidden");
  departure.classList.remove("departing", "ready");
  document.getElementById("certificate-modal").classList.add("hidden");
  document.querySelector("#certificate-modal .certificate").classList.remove("folding");
  closeCheckModal();
  closeOverweightWarning();

  if (musicTimer !== null) window.clearInterval(musicTimer);
  musicTimer = null;
  musicStep = 0;
  if (musicMaster && audioContext) {
    musicMaster.gain.setTargetAtTime(musicEnabled ? 0.07 : 0.0001, audioContext.currentTime, 0.04);
  }

  mode = "challenge";
  difficulty = "normal";
  currentChallenge = generateChallenge(difficulty);
  bag = [];
  wasOverweight = false;
  studentName = "";

  document.getElementById("suitcase-picker").classList.remove("hidden");
  document.getElementById("passport-screen").classList.add("hidden");
  document.getElementById("game-screen").classList.add("hidden");
  document.getElementById("student-name").value = "";
  document.getElementById("passport-name-preview").textContent = "여행자 이름";
  document.getElementById("passport-suitcase").textContent = "";
  document.getElementById("passport-destination").textContent = "";
  document.getElementById("traveler-welcome").textContent = "여행자";
  document.getElementById("traveler-mission").textContent = "짐을 골라 담아 봐요!";
  document.getElementById("custom-target").value = "5.00";
  document.getElementById("calculation-notes").value = "";
  document.getElementById("music-status").textContent =
    musicEnabled ? "여행지를 골라 보세요." : "음악 꺼짐";

  renderBag();
  setMode("challenge");
  updateDifficultyButtons();
  selectedSuitcase = null;
  selectedDestination = null;
  renderSuitcaseOptions();
  renderDestinationOptions();
  updateStartButton();
  updateSuitcaseArtwork();
  document.querySelector("#suitcase-options button").focus();
}

function closeCheckModal() {
  document.getElementById("check-modal").classList.add("hidden");
}

function showCheckModal(isMatch) {
  const card = document.getElementById("check-card");
  const certificateButton = document.getElementById("view-certificate");
  card.classList.toggle("success", isMatch);
  document.getElementById("check-icon").textContent = isMatch ? "🎉" : "🤔";
  document.getElementById("check-title").textContent =
    isMatch ? "참 잘했어요!" : "조금 달라요";
  document.getElementById("check-message").textContent =
    isMatch
      ? "목표 무게와 딱 맞아요!"
      : "짐을 다시 살펴봐요.";
  certificateButton.classList.toggle("hidden", !isMatch);
  document.querySelector("#check-card .check-dismiss").textContent =
    isMatch ? "짐 다시 보기" : "다시 해보기";
  document.getElementById("check-modal").classList.remove("hidden");
}

function checkAnswer() {
  const target = currentTarget();
  const total = bag.reduce((sum, id) => sum + ITEMS[id].weight, 0);
  if (!bag.length) {
    showCheckModal(false);
    document.getElementById("check-message").textContent =
      "짐을 하나 이상 담아 주세요.";
    return;
  }
  const isMatch = target === total;
  if (!isMatch) {
    showCheckModal(false);
    document.getElementById("check-message").textContent = total > target
      ? "목표보다 짐이 무거워요. 짐을 조금 빼 볼까요?"
      : "목표보다 짐이 가벼워요. 짐을 더 골라 볼까요?";
    return;
  }
  showCheckModal(true);
}

function viewCertificate() {
  closeCheckModal();
  const target = currentTarget();
  const total = bag.reduce((sum, id) => sum + ITEMS[id].weight, 0);
  document.getElementById("packed-items").innerHTML = bag.map(id => `
    <li><span>✅ ${ITEMS[id].name}</span><strong>${weightText(ITEMS[id].weight)}</strong></li>
  `).join("");
  document.getElementById("certificate-weight").textContent = weightText(total);
  document.getElementById("certificate-title").textContent =
    `${studentName} 친구의 수하물 확인서`;
  document.getElementById("certificate-destination").textContent =
    `✈️ 여행지: ${DESTINATIONS[selectedDestination].city}, ${DESTINATIONS[selectedDestination].country}`;
  document.getElementById("certificate-date").textContent =
    new Date().toLocaleDateString("ko-KR", { year: "numeric", month: "long", day: "numeric" });
  document.getElementById("certificate-modal").classList.remove("hidden");
}

function renderItems() {
  const visibleItems = Object.keys(ITEMS).filter(id =>
    mode !== "challenge" || difficulty !== "easy" || ITEMS[id].weight % 10 === 0
  );
  const cards = visibleItems.map(id => `
    <article class="item-card" data-item-id="${id}" draggable="true" aria-label="${ITEMS[id].name} ${weightText(ITEMS[id].weight)}"
      ondragstart="startDrag(event, 'tray', '${id}')">
      <div class="item-art" style="background:${ITEMS[id].color}">${itemImage(id)}</div>
      <span class="item-name">${ITEMS[id].name}</span>
      <span class="item-weight">${weightText(ITEMS[id].weight)}</span>
      <button class="add-button" onclick="addItem('${id}')">+ 담기</button>
    </article>
  `).join("");
  const visualCopy = cards.replace(/<button class="add-button"/g, '<button class="add-button" tabindex="-1"');
  document.getElementById("conveyor-track").innerHTML =
    `<div class="conveyor-group">${cards}</div>` +
    `<div class="conveyor-group" aria-hidden="true">${visualCopy}</div>`;
  document.getElementById("conveyor-track").style.left = "0px";
}

function updateItemAvailability() {
  document.querySelectorAll(".item-card").forEach(card => {
    const itemId = card.dataset.itemId;
    const limitReached = bag.filter(id => id === itemId).length >= 2;
    const addButton = card.querySelector(".add-button");
    card.draggable = !limitReached;
    card.setAttribute("aria-disabled", String(limitReached));
    addButton.disabled = limitReached;
    addButton.textContent = limitReached ? "최대 2개" : "+ 담기";
  });
}

function renderBag() {
  const container = document.getElementById("bag-items");
  const suitcaseZone = document.getElementById("suitcase-zone");
  if (!bag.length) {
    container.innerHTML = "";
    suitcaseZone.classList.add("empty");
    return;
  }
  suitcaseZone.classList.remove("empty");
  container.innerHTML = bag.map((id, index) => `
    <div class="bag-item" draggable="true" ondragstart="startDrag(event, 'bag', '${index}')">
      ${itemImage(id)}<span>${ITEMS[id].name}<br>${weightText(ITEMS[id].weight)}</span>
      <button class="remove-button" aria-label="${ITEMS[id].name} 빼기"
        onclick="removeItem(${index}); event.stopPropagation()">×</button>
    </div>
  `).join("");
}

function currentTarget() {
  if (mode === "challenge") return currentChallenge.target;
  const entered = Number(document.getElementById("custom-target").value);
  if (!Number.isFinite(entered)) return 0;
  return Math.max(0, Math.min(1500, Math.round(entered * 100)));
}

function updateDisplay(itemAdded = false) {
  const target = currentTarget();
  const total = bag.reduce((sum, id) => sum + ITEMS[id].weight, 0);
  const isOverweight = total > target;
  if (isOverweight && (!wasOverweight || itemAdded)) showOverweightWarning();
  else if (!isOverweight && wasOverweight) closeOverweightWarning();
  wasOverweight = isOverweight;
  updateItemAvailability();
  document.getElementById("problem-copy").textContent =
    mode === "challenge"
      ? `이번 목표는 ${targetWeightText(target)}`
      : `내가 정한 목표는 ${weightText(target)}`;
  document.getElementById("destination-banner").textContent =
    `✈️ ${DESTINATIONS[selectedDestination].city} · ${DESTINATIONS[selectedDestination].country}`;
  document.getElementById("target-weight").textContent = targetWeightText(target);
  document.getElementById("feedback").className = "feedback near";
  document.getElementById("feedback").textContent =
    "짐을 다 골랐나요? 무게를 확인해 봐요.";

  document.getElementById("answer-box").classList.toggle("hidden", mode !== "challenge");
  if (mode === "challenge") {
    const answerIds = currentChallenge.items;
    const calculation = answerIds.map(id => weightText(ITEMS[id].weight)).join(" + ");
    const names = answerIds.map(id => `${ITEMS[id].name} ${weightText(ITEMS[id].weight)}`).join(" + ");
    document.getElementById("answer").textContent = `${names} = ${calculation} = ${targetWeightText(target)}`;
  }
}

function draw() {
  renderItems();
  renderBag();
  updateDisplay();
}

function setMode(nextMode) {
  mode = nextMode;
  document.getElementById("challenge-mode").classList.toggle("active", mode === "challenge");
  document.getElementById("custom-mode").classList.toggle("active", mode === "custom");
  document.getElementById("custom-setting").classList.toggle("hidden", mode !== "custom");
  document.getElementById("difficulty-controls").classList.toggle("hidden", mode !== "challenge");
  document.getElementById("new-problem").classList.toggle("hidden", mode !== "challenge");
  renderItems();
  updateDisplay();
}

function setDifficulty(nextDifficulty) {
  if (mode !== "challenge" || difficulty === nextDifficulty) return;
  difficulty = nextDifficulty;
  currentChallenge = generateChallenge(difficulty, currentChallenge.target);
  bag = [];
  closeOverweightWarning();
  wasOverweight = false;
  renderItems();
  renderBag();
  updateDifficultyButtons();
  updateDisplay();
}

function updateDifficultyButtons() {
  document.querySelectorAll("[data-difficulty]").forEach(button => {
    const isSelected = button.dataset.difficulty === difficulty;
    button.classList.toggle("active", isSelected);
    button.setAttribute("aria-pressed", String(isSelected));
  });
  document.getElementById("difficulty-description").textContent = {
    easy: "정수 kg로 맞추기",
    normal: "소수 첫째 자리까지",
    challenge: "소수 둘째 자리까지"
  }[difficulty];
}

function addItem(id) {
  if (!ITEMS[id]) return;
  if (bag.filter(itemId => itemId === id).length >= 2) {
    const feedback = document.getElementById("feedback");
    feedback.className = "feedback limit";
    feedback.textContent = "같은 짐은 2개까지만 담을 수 있어요.";
    return;
  }
  bag.push(id);
  const suitcaseZone = document.getElementById("suitcase-zone");
  suitcaseZone.classList.add("packing");
  window.setTimeout(() => suitcaseZone.classList.remove("packing"), 700);
  renderBag();
  updateDisplay(true);
}

function removeItem(index) {
  bag.splice(index, 1);
  renderBag();
  updateDisplay();
}

function clearBag() {
  bag = [];
  renderBag();
  updateDisplay();
}

function newChallenge() {
  currentChallenge = generateChallenge(difficulty, currentChallenge.target);
  updateDisplay();
}

function startDrag(event, source, value) {
  dragging = { source, value };
  event.dataTransfer.effectAllowed = "move";
  event.dataTransfer.setData("text/plain", JSON.stringify(dragging));
}

function allowDrop(event) {
  event.preventDefault();
  event.currentTarget.classList.add("over");
}

function leaveDrop(event) {
  event.currentTarget.classList.remove("over");
}

function dropOnBag(event) {
  event.preventDefault();
  event.currentTarget.classList.remove("over");
  const payload = JSON.parse(event.dataTransfer.getData("text/plain") || "null");
  if (payload && payload.source === "tray" && ITEMS[payload.value]) addItem(payload.value);
}

function dropOnTray(event) {
  event.preventDefault();
  const payload = JSON.parse(event.dataTransfer.getData("text/plain") || "null");
  if (payload && payload.source === "bag") removeItem(Number(payload.value));
}

function startConveyorDrag(event) {
  if ((event.pointerType === "mouse" && event.button !== 0) || event.target.closest(".item-card")) return;
  const track = document.getElementById("conveyor-track");
  conveyorPointerId = event.pointerId;
  conveyorStartX = event.clientX;
  conveyorStartOffset = Number.parseFloat(track.style.left) || 0;
  event.currentTarget.setPointerCapture(event.pointerId);
  event.currentTarget.classList.add("dragging");
}

function moveConveyor(event) {
  if (event.pointerId !== conveyorPointerId) return;
  const track = document.getElementById("conveyor-track");
  const loopWidth = track.querySelector(".conveyor-group").getBoundingClientRect().width;
  const offset = conveyorStartOffset + event.clientX - conveyorStartX;
  const wrappedOffset = -(((-offset % loopWidth) + loopWidth) % loopWidth);
  track.style.left = `${wrappedOffset}px`;
}

function stopConveyorDrag(event) {
  if (event.pointerId !== conveyorPointerId) return;
  conveyorPointerId = null;
  event.currentTarget.classList.remove("dragging");
}

document.getElementById("custom-target").addEventListener("input", () => updateDisplay());
document.getElementById("student-name").addEventListener("input", event => {
  event.currentTarget.setCustomValidity("");
  const previewName = event.currentTarget.value.trim();
  document.getElementById("passport-name-preview").textContent =
    previewName ? `여권 소지자 · ${previewName}` : "여행자 이름";
});
document.getElementById("item-grid").addEventListener("dragover", event => event.preventDefault());
document.getElementById("item-grid").addEventListener("drop", dropOnTray);
document.getElementById("item-grid").addEventListener("pointerdown", startConveyorDrag);
document.getElementById("item-grid").addEventListener("pointermove", moveConveyor);
document.getElementById("item-grid").addEventListener("pointerup", stopConveyorDrag);
document.getElementById("item-grid").addEventListener("pointercancel", stopConveyorDrag);
document.addEventListener("keydown", event => {
  if (event.key === "Escape") {
    closeCertificate();
    closeCheckModal();
  }
});
renderSuitcaseOptions();
renderDestinationOptions();
updateSuitcaseArtwork();
updateStartButton();
document.getElementById("suitcase-options").addEventListener("click", event => {
  const option = event.target.closest("[data-suitcase-index]");
  if (option) selectSuitcase(Number(option.dataset.suitcaseIndex));
});
document.getElementById("destination-options").addEventListener("click", event => {
  const option = event.target.closest("[data-destination-index]");
  if (option) selectDestination(Number(option.dataset.destinationIndex));
});
document.getElementById("start-journey").addEventListener("click", startJourney);
document.getElementById("passport-form").addEventListener("submit", startPacking);
document.getElementById("passport-back").addEventListener("click", returnToSelection);
document.getElementById("music-toggle").addEventListener("click", toggleMusic);
document.getElementById("warning-dismiss").addEventListener("click", closeOverweightWarning);
</script>
</body>
</html>
"""

APP_HTML = (
    APP_HTML.replace("__ITEM_DATA__", json.dumps(ITEMS, ensure_ascii=False))
)

components.html(APP_HTML, height=1280, scrolling=True)
