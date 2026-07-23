const dropzone = document.getElementById("dropzone");
const fileInput = document.getElementById("fileInput");
const dzEmpty = document.getElementById("dzEmpty");
const dzPreview = document.getElementById("dzPreview");

const questionList = document.getElementById("questionList");
const askBtn = document.getElementById("askBtn");
const askBtnLabel = document.getElementById("askBtnLabel");
const askBtnSpinner = document.getElementById("askBtnSpinner");
const askAllBtn = document.getElementById("askAllBtn");
const clearBtn = document.getElementById("clearBtn");

const emptyState = document.getElementById("emptyState");
const qaHistory = document.getElementById("qaHistory");

let selectedFile = null;
let selectedQid = null;
let questions = [];

// ===== Load danh sach 10 cau hoi co dinh =====
async function loadQuestions() {
  try {
    const res = await fetch("/api/questions");
    const data = await res.json();
    questions = data.questions;
  } catch (e) {
    // Fallback tinh (phong khi backend chua san sang) — van cho xem duoc giao dien
    questions = [
      { qid: "Q1", text: "Vỉa hè trong ảnh có bị lấn chiếm/hư hỏng hoặc vi phạm không?" },
      { qid: "Q2", text: "Loại hình kinh doanh nào đang lấn chiếm vỉa hè?" },
      { qid: "Q3", text: "Có biển hiệu/biển quảng cáo nào bị coi là lấn chiếm vỉa hè không?" },
      { qid: "Q4", text: "Có vật liệu/thiết bị/máy móc nào đang lấn chiếm vỉa hè không?" },
      { qid: "Q5", text: "Loại phương tiện nào đang đỗ trái phép trên vỉa hè?" },
      { qid: "Q6", text: "Trong ảnh có bao nhiêu phương tiện bị coi là đỗ trái phép trên vỉa hè?" },
      { qid: "Q7", text: "Có xe nào đang di chuyển vi phạm trên vỉa hè trong ảnh không?" },
      { qid: "Q8", text: "Vỉa hè có loại vật cản/cấu trúc nào đang lấn chiếm?" },
      { qid: "Q9", text: "Bề mặt vỉa hè có bị bong tróc/sụt lún hoặc hư hỏng gây nguy hiểm không?" },
      { qid: "Q10", text: "Người đi bộ còn lối đi thông suốt trên vỉa hè trong ảnh không?" },
    ];
  }
  renderQuestionList();
}

function renderQuestionList() {
  questionList.innerHTML = "";
  questions.forEach((q) => {
    const el = document.createElement("div");
    el.className = "q-option";
    el.dataset.qid = q.qid;
    el.innerHTML = `<span class="q-option-id">${q.qid}</span><span class="q-option-text">${escapeHtml(q.text)}</span>`;
    el.addEventListener("click", () => selectQuestion(q.qid));
    questionList.appendChild(el);
  });
}

function selectQuestion(qid) {
  selectedQid = qid;
  document.querySelectorAll(".q-option").forEach((el) => {
    el.classList.toggle("selected", el.dataset.qid === qid);
  });
  updateAskBtnState();
}

// ===== Upload interactions =====
dropzone.addEventListener("click", () => fileInput.click());
["dragenter", "dragover"].forEach((evt) =>
  dropzone.addEventListener(evt, (e) => { e.preventDefault(); dropzone.classList.add("dragover"); })
);
["dragleave", "drop"].forEach((evt) =>
  dropzone.addEventListener(evt, (e) => { e.preventDefault(); dropzone.classList.remove("dragover"); })
);
dropzone.addEventListener("drop", (e) => {
  const file = e.dataTransfer.files[0];
  if (file) handleFile(file);
});
fileInput.addEventListener("change", (e) => {
  const file = e.target.files[0];
  if (file) handleFile(file);
});

function handleFile(file) {
  if (!file.type.startsWith("image/")) return;
  selectedFile = file;
  const url = URL.createObjectURL(file);
  dzPreview.src = url;
  dzPreview.hidden = false;
  dzEmpty.hidden = true;
  updateAskBtnState();
}

function updateAskBtnState() {
  askBtn.disabled = !(selectedFile && selectedQid);
  askAllBtn.disabled = !selectedFile;
}

// ===== Hoi 1 cau =====
askBtn.addEventListener("click", async () => {
  if (!selectedFile || !selectedQid) return;
  setAsking(true);

  const formData = new FormData();
  formData.append("file", selectedFile);
  formData.append("qid", selectedQid);

  try {
    const res = await fetch("/api/ask", { method: "POST", body: formData });
    if (!res.ok) {
      const err = await res.json().catch(() => ({}));
      throw new Error(err.error || `Lỗi server (${res.status})`);
    }
    const result = await res.json();
    addQaItem(result);
  } catch (err) {
    alert("Có lỗi khi trả lời: " + err.message);
  } finally {
    setAsking(false);
  }
});

// ===== Tra loi tat ca 10 cau =====
askAllBtn.addEventListener("click", async () => {
  if (!selectedFile) return;
  setAsking(true, true);

  const formData = new FormData();
  formData.append("file", selectedFile);

  try {
    const res = await fetch("/api/analyze", { method: "POST", body: formData });
    if (!res.ok) {
      const err = await res.json().catch(() => ({}));
      throw new Error(err.error || `Lỗi server (${res.status})`);
    }
    const data = await res.json();
    data.results.forEach((r) => addQaItem(r));
  } catch (err) {
    alert("Có lỗi khi phân tích: " + err.message);
  } finally {
    setAsking(false, true);
  }
});

clearBtn.addEventListener("click", () => {
  qaHistory.innerHTML = "";
  qaHistory.hidden = true;
  clearBtn.hidden = true;
  emptyState.hidden = false;
});

function setAsking(isAsking, isAll) {
  askBtn.disabled = isAsking || !(selectedFile && selectedQid);
  askAllBtn.disabled = isAsking || !selectedFile;
  if (!isAll) {
    askBtnLabel.textContent = isAsking ? "Đang trả lời..." : "Trả lời";
    askBtnSpinner.hidden = !isAsking;
  } else {
    askAllBtn.textContent = isAsking ? "Đang phân tích 10 câu..." : "Trả lời tất cả 10 câu";
  }
}

function addQaItem(r) {
  emptyState.hidden = true;
  qaHistory.hidden = false;
  clearBtn.hidden = false;

  const item = document.createElement("div");
  item.className = "qa-item";

  item.innerHTML = `
    <div class="qa-item-top">
      <span class="q-id">${r.qid}</span>
    </div>
    <div class="qa-question"><span class="qmark">?</span><span>${escapeHtml(r.question)}</span></div>
    <div class="qa-answer">${escapeHtml(capitalize(r.answer))}</div>
    <div class="q-legal">
      <svg width="13" height="13" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
        <path d="M12 3v18M5 7h14M6 7l-3 8a4 4 0 0 0 6 0L6 7ZM18 7l-3 8a4 4 0 0 0 6 0L18 7Z" stroke="#9aa5b8" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
      </svg>
      <span>${escapeHtml(r.legal_note)}</span>
    </div>
  `;
  // Cau tra loi moi nhat hien LEN DAU de de theo doi
  qaHistory.insertBefore(item, qaHistory.firstChild);
}

function escapeHtml(str) {
  const div = document.createElement("div");
  div.textContent = str;
  return div.innerHTML;
}

function capitalize(s) {
  if (!s) return s;
  return s.charAt(0).toUpperCase() + s.slice(1);
}

loadQuestions();
