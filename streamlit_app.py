import json

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(page_title="꼬마 여행단의 캐리어 챌린지", page_icon="🧳")

ITEMS = {
    "book": {"name": "책", "weight": 4, "color": "#ffd166"},
    "shirt": {"name": "티셔츠", "weight": 3, "color": "#ff8fab"},
    "pants": {"name": "바지", "weight": 5, "color": "#8ecae6"},
    "shoes": {"name": "운동화", "weight": 8, "color": "#b8e0a5"},
    "towel": {"name": "수건", "weight": 2, "color": "#cdb4db"},
    "bottle": {"name": "물병", "weight": 6, "color": "#90dbf4"},
    "camera": {"name": "카메라", "weight": 7, "color": "#adb5bd"},
    "snack": {"name": "간식", "weight": 2, "color": "#ffc8a2"},
    "hat": {"name": "모자", "weight": 1, "color": "#f4a261"},
    "charger": {"name": "충전기", "weight": 2, "color": "#c3aed6"},
    "umbrella": {"name": "우산", "weight": 4, "color": "#90be6d"},
}

CHALLENGES = [
    {"target": 12, "items": ["book", "shirt", "pants"]},
    {"target": 15, "items": ["shoes", "book", "towel", "hat"]},
    {"target": 18, "items": ["camera", "pants", "umbrella", "snack"]},
    {"target": 22, "items": ["shoes", "bottle", "book", "snack", "charger"]},
]

APP_HTML = r"""
<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  * { box-sizing: border-box; }
  body {
    margin: 0;
    color: #332b44;
    background: #fffaf3;
    font-family: "Apple SD Gothic Neo", "Malgun Gothic", sans-serif;
  }
  .app { max-width: 1080px; margin: 0 auto; padding: 18px 18px 26px; }
  .hero {
    display: flex; align-items: center; gap: 18px; padding: 20px 24px;
    border: 2px solid #f4d9b8; border-radius: 25px;
    background: linear-gradient(110deg, #fff1d6, #ffe9f0);
  }
  .hero-badge {
    display: grid; flex: 0 0 76px; height: 76px; place-items: center;
    border-radius: 22px; background: #fff; font-size: 45px;
    box-shadow: 0 4px 0 #f1d3b7;
  }
  h1 { margin: 0 0 6px; font-size: clamp(24px, 4vw, 34px); }
  .hero p { margin: 0; color: #665c75; line-height: 1.5; }
  .panel {
    margin-top: 16px; padding: 18px; border: 2px solid #eee4d8;
    border-radius: 22px; background: #fff;
    box-shadow: 0 4px 0 #f4eee8;
  }
  .target-row { display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap; }
  .mode-buttons { display: flex; gap: 8px; }
  button {
    border: 0; border-radius: 13px; padding: 10px 15px; color: #443850;
    background: #f3edf7; font: inherit; font-weight: 700; cursor: pointer;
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
  .game-grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 16px; }
  h2 { margin: 0 0 4px; font-size: 21px; }
  .hint { margin: 0 0 13px; color: #756c80; font-size: 14px; }
  .conveyor-window {
    position: relative; overflow: hidden; padding: 8px 0 18px;
    border-radius: 15px; background: #fffaf3;
  }
  .conveyor-track {
    display: flex; width: max-content;
    animation: conveyor-move 36s linear infinite;
  }
  .conveyor-window:hover .conveyor-track { animation-play-state: paused; }
  .conveyor-group { display: flex; flex: 0 0 auto; gap: 10px; padding-right: 10px; }
  @keyframes conveyor-move { to { transform: translateX(-50%); } }
  .item-card {
    flex: 0 0 112px; padding: 9px 7px; text-align: center;
    border: 2px solid #f1e8dd; border-radius: 17px; background: #fffdf9;
    cursor: grab; user-select: none;
  }
  .item-card:active { cursor: grabbing; }
  .item-card:hover { border-color: #ffbd8b; transform: translateY(-2px); }
  .conveyor-belt {
    position: absolute; right: 0; bottom: 0; left: 0; height: 15px;
    border: 2px solid #796c83; border-radius: 99px;
    background: repeating-linear-gradient(105deg, #c8bdcf 0 12px, #a99caf 12px 24px);
  }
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
  .item-art svg { width: 58px; height: 52px; }
  .item-name { display: block; overflow: hidden; font-size: 13px; font-weight: 800; text-overflow: ellipsis; white-space: nowrap; }
  .item-weight { display: block; margin-top: 2px; color: #766d7f; font-size: 12px; }
  .add-button { width: 100%; margin-top: 7px; padding: 7px 4px; border-radius: 10px; color: #fff; background: #58a987; font-size: 12px; }
  .suitcase-zone {
    min-height: 270px; padding: 13px; border: 3px dashed #c9b5e5;
    border-radius: 20px; background: #fbf8ff; text-align: center;
    transition: background .15s, border-color .15s, transform .15s;
  }
  .suitcase-zone.over { border-color: #ff9a76; background: #fff1e9; transform: scale(1.01); }
  .suitcase-art { width: min(230px, 80%); height: 135px; }
  .drop-hint { margin: 0 0 8px; color: #746785; font-size: 13px; font-weight: 700; }
  .bag-items { display: flex; min-height: 55px; justify-content: center; align-content: flex-start; gap: 7px; flex-wrap: wrap; }
  .bag-item {
    display: flex; align-items: center; gap: 5px; padding: 5px 7px;
    border: 1px solid #e8dff1; border-radius: 12px; background: #fff;
    font-size: 12px; font-weight: 700; cursor: grab;
  }
  .bag-item svg { width: 28px; height: 25px; }
  .remove-button { padding: 2px 6px; color: #fff; background: #e87979; font-size: 12px; }
  .empty-bag { margin: 4px 0; color: #8b8195; font-size: 13px; }
  .clear-button { margin-top: 10px; padding: 8px 12px; color: #6f6479; background: #eee9f2; font-size: 13px; }
  .stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }
  .stat { padding: 13px; border-radius: 16px; background: #f8f4fc; text-align: center; }
  .stat-label { display: block; color: #756a82; font-size: 13px; font-weight: 700; }
  .stat-value { display: block; margin-top: 4px; font-size: 23px; font-weight: 900; }
  .progress-track { height: 13px; margin-top: 13px; overflow: hidden; border-radius: 99px; background: #eee8f2; }
  .progress-bar { width: 0; height: 100%; border-radius: inherit; background: linear-gradient(90deg, #86d6aa, #ffc766); transition: width .25s; }
  .feedback { margin: 14px 0 0; padding: 12px 14px; border-radius: 14px; font-weight: 800; }
  .feedback.good { color: #256c4b; background: #e5f8ec; }
  .feedback.near { color: #66528b; background: #f0eafe; }
  .feedback.over { color: #9c5735; background: #fff0df; }
  details { margin-top: 12px; padding: 11px 13px; border-radius: 13px; background: #fff8e9; }
  summary { cursor: pointer; font-weight: 800; }
  .answer { margin: 10px 0 0; color: #645875; line-height: 1.7; }
  .hidden { display: none !important; }
  @media (max-width: 700px) {
    .app { padding: 10px; }
    .hero { padding: 15px; gap: 12px; }
    .hero-badge { flex-basis: 58px; height: 58px; font-size: 35px; }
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
      <h1>꼬마 여행단의 캐리어 챌린지!</h1>
      <p>움직이는 컨베이어 벨트에서 물건을 캐리어로 옮기고 무게를 맞춰요. ✈️</p>
    </div>
  </header>

  <section class="panel">
    <div class="target-row">
      <div>
        <strong>어떤 미션을 할까요?</strong>
        <div class="mode-buttons" style="margin-top:9px">
          <button id="challenge-mode" class="active" onclick="setMode('challenge')">🎯 미션 도전</button>
          <button id="custom-mode" onclick="setMode('custom')">✏️ 목표 직접 정하기</button>
        </div>
      </div>
      <div id="custom-setting" class="target-setting hidden">
        <label for="custom-target">목표 무게</label>
        <input id="custom-target" type="number" min="0" max="10" step="0.1" value="1.5">
        <span>kg</span>
      </div>
      <button id="new-problem" class="new-problem" onclick="newChallenge()">🎲 새 미션</button>
    </div>
    <p id="problem-copy" class="problem-copy"></p>
  </section>

  <div class="game-grid">
    <section class="panel">
      <h2>🎒 컨베이어 벨트</h2>
      <p class="hint">움직이는 물건을 캐리어로 끌어 놓거나, ‘담기’ 버튼을 눌러요.</p>
      <div id="item-grid" class="conveyor-window">
        <div id="conveyor-track" class="conveyor-track"></div>
        <div class="conveyor-belt" aria-hidden="true"></div>
      </div>
    </section>

    <section class="panel">
      <h2>🧳 내 캐리어</h2>
      <p class="hint">물건을 여기에 놓으면 가방에 들어가요. 가방 안의 물건을 다시 끌어내도 돼요.</p>
      <div id="suitcase-zone" class="suitcase-zone"
           ondragover="allowDrop(event)" ondragleave="leaveDrop(event)" ondrop="dropOnBag(event)">
        <svg class="suitcase-art" viewBox="0 0 240 145" role="img" aria-label="열린 보라색 여행 캐리어 그림">
          <path d="M92 33V20c0-9 7-15 16-15h25c9 0 16 6 16 15v13h-12V21c0-3-2-5-5-5h-23c-3 0-5 2-5 5v12z" fill="#8067c7"/>
          <path d="M20 53Q20 42 32 39l82-17 84 17q12 3 12 14v68q0 12-12 14l-78 12-88-14q-12-2-12-14z" fill="#b9a5e5" stroke="#7059b4" stroke-width="4"/>
          <path d="M22 56l91 18 94-18v61l-94 16-91-16z" fill="#8f78cf" stroke="#7059b4" stroke-width="4"/>
          <path d="M113 74v59M52 62v63M174 63v61" stroke="#d8cdf2" stroke-width="4" stroke-linecap="round"/>
          <path d="M43 139v5m144-5v5" stroke="#51486a" stroke-width="7" stroke-linecap="round"/>
          <circle cx="39" cy="111" r="4" fill="#ffe08a"/><circle cx="190" cy="107" r="4" fill="#ffe08a"/>
          <path d="M110 91h10" stroke="#ffe08a" stroke-width="5" stroke-linecap="round"/>
        </svg>
        <p class="drop-hint">👇 여기에 물건을 끌어다 놓아요!</p>
        <div id="bag-items" class="bag-items"></div>
      </div>
      <button class="clear-button" onclick="clearBag()">🧹 캐리어 비우기</button>
    </section>
  </div>

  <section class="panel">
    <h2>⚖️ 무게 확인</h2>
    <div class="stats" style="margin-top:12px">
      <div class="stat"><span class="stat-label">현재 캐리어 무게</span><strong id="current-weight" class="stat-value">0.0 kg</strong></div>
      <div class="stat"><span class="stat-label">목표 무게</span><strong id="target-weight" class="stat-value">1.2 kg</strong></div>
      <div class="stat"><span id="difference-label" class="stat-label">남은 무게</span><strong id="difference" class="stat-value">1.2 kg</strong></div>
    </div>
    <div class="progress-track" aria-label="목표 무게 진행 정도"><div id="progress-bar" class="progress-bar"></div></div>
    <p id="feedback" class="feedback near" role="status"></p>
    <details id="answer-box">
      <summary>💡 정답 조합 보기</summary>
      <p id="answer" class="answer"></p>
    </details>
  </section>
</main>

<script>
const ITEMS = __ITEM_DATA__;
const CHALLENGES = __CHALLENGE_DATA__;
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
  umbrella: '<path d="M50 15Q20 17 13 48q18-13 37 0 19-13 37 0Q80 17 50 15z" fill="#90be6d" stroke="#4f7041" stroke-width="4"/><path d="M50 19v41q0 13 11 13 9 0 9-9" fill="none" stroke="#4f7041" stroke-width="5" stroke-linecap="round"/><path d="M50 20v29" stroke="#dff2c8" stroke-width="3"/>'
};

let mode = "challenge";
let challengeIndex = 0;
let bag = [];
let dragging = null;

function weightText(tenths) {
  return `${Math.floor(tenths / 10)}.${tenths % 10} kg`;
}

function itemImage(id) {
  return `<svg viewBox="0 0 100 82" role="img" aria-label="${ITEMS[id].name} 그림">${ITEM_ART[id]}</svg>`;
}

function renderItems() {
  const cards = Object.keys(ITEMS).map(id => `
    <article class="item-card" draggable="true" aria-label="${ITEMS[id].name} ${weightText(ITEMS[id].weight)}"
      ondragstart="startDrag(event, 'tray', '${id}')">
      <div class="item-art" style="background:${ITEMS[id].color}">${itemImage(id)}</div>
      <span class="item-name">${ITEMS[id].name}</span>
      <span class="item-weight">${weightText(ITEMS[id].weight)}</span>
      <button class="add-button" onclick="addItem('${id}')">+ 담기</button>
    </article>
  `).join("");
  const visualCopy = cards.replace(/<button class="add-button"/g, '<button class="add-button" tabindex="-1"');
  document.getElementById("conveyor-track").innerHTML =
    `<div class="conveyor-group">${cards}</div><div class="conveyor-group" aria-hidden="true">${visualCopy}</div>`;
}

function renderBag() {
  const container = document.getElementById("bag-items");
  if (!bag.length) {
    container.innerHTML = '<p class="empty-bag">아직 캐리어가 비었어요. 물건을 담아 주세요!</p>';
    return;
  }
  container.innerHTML = bag.map((id, index) => `
    <div class="bag-item" draggable="true" ondragstart="startDrag(event, 'bag', '${index}')">
      ${itemImage(id)}<span>${ITEMS[id].name}<br>${weightText(ITEMS[id].weight)}</span>
      <button class="remove-button" aria-label="${ITEMS[id].name} 빼기"
        onclick="removeItem(${index}); event.stopPropagation()">×</button>
    </div>
  `).join("");
}

function currentTarget() {
  if (mode === "challenge") return CHALLENGES[challengeIndex].target;
  const entered = Number(document.getElementById("custom-target").value);
  if (!Number.isFinite(entered)) return 0;
  return Math.max(0, Math.min(100, Math.round(entered * 10)));
}

function updateDisplay() {
  const target = currentTarget();
  const total = bag.reduce((sum, id) => sum + ITEMS[id].weight, 0);
  const difference = target - total;
  document.getElementById("problem-copy").textContent =
    mode === "challenge"
      ? `미션: 캐리어 무게를 ${weightText(target)}에 맞춰 보세요!`
      : `내가 정한 목표는 ${weightText(target)}예요. 물건을 골라 담아 보세요!`;
  document.getElementById("current-weight").textContent = weightText(total);
  document.getElementById("target-weight").textContent = weightText(target);
  document.getElementById("difference-label").textContent =
    difference > 0 ? "남은 무게" : difference < 0 ? "초과한 무게" : "목표와의 차이";
  document.getElementById("difference").textContent = weightText(Math.abs(difference));

  const progress = target ? Math.min(total / target, 1) * 100 : (total === 0 ? 100 : 0);
  document.getElementById("progress-bar").style.width = `${progress}%`;
  const feedback = document.getElementById("feedback");
  if (difference === 0) {
    feedback.className = "feedback good";
    feedback.textContent = "🎉 딱 맞췄어요! 소수의 덧셈과 뺄셈 실력이 최고예요!";
  } else if (difference > 0) {
    feedback.className = "feedback near";
    feedback.textContent = `조금만 더! ${weightText(difference)}만큼 더 담으면 돼요.`;
  } else {
    feedback.className = "feedback over";
    feedback.textContent = `앗, ${weightText(-difference)}만큼 무거워요. 물건을 조금 빼 볼까요?`;
  }

  document.getElementById("answer-box").classList.toggle("hidden", mode !== "challenge");
  if (mode === "challenge") {
    const answerIds = CHALLENGES[challengeIndex].items;
    const calculation = answerIds.map(id => weightText(ITEMS[id].weight)).join(" + ");
    const names = answerIds.map(id => `${ITEMS[id].name} ${weightText(ITEMS[id].weight)}`).join(" + ");
    document.getElementById("answer").textContent = `${names} = ${calculation} = ${weightText(target)}`;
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
  document.getElementById("new-problem").classList.toggle("hidden", mode !== "challenge");
  updateDisplay();
}

function addItem(id) {
  bag.push(id);
  renderBag();
  updateDisplay();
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
  if (CHALLENGES.length > 1) {
    const previousIndex = challengeIndex;
    while (challengeIndex === previousIndex) {
      challengeIndex = Math.floor(Math.random() * CHALLENGES.length);
    }
  }
  clearBag();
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

document.getElementById("custom-target").addEventListener("input", updateDisplay);
document.getElementById("item-grid").addEventListener("dragover", event => event.preventDefault());
document.getElementById("item-grid").addEventListener("drop", dropOnTray);
draw();
</script>
</body>
</html>
"""

APP_HTML = (
    APP_HTML.replace("__ITEM_DATA__", json.dumps(ITEMS, ensure_ascii=False))
    .replace("__CHALLENGE_DATA__", json.dumps(CHALLENGES, ensure_ascii=False))
)

components.html(APP_HTML, height=1120, scrolling=True)
