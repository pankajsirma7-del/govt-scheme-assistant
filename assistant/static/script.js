const form = document.querySelector("#question-form");
const questionInput = document.querySelector("#question");
const askButton = document.querySelector("#ask-button");
const messages = document.querySelector("#messages");
const emptyChat = document.querySelector("#empty-chat");
const monument = document.querySelector(".monument");

function addMessage(text, kind, sources = []) {
  const row = document.createElement("article");
  row.className = `message ${kind}-message`;

  if (kind === "assistant") {
    const avatar = document.createElement("div");
    avatar.className = "avatar";
    avatar.textContent = "S";
    avatar.setAttribute("aria-hidden", "true");
    row.append(avatar);
  }

  const bubble = document.createElement("div");
  bubble.className = "bubble";
  const paragraph = document.createElement("p");
  paragraph.textContent = text;
  bubble.append(paragraph);

  if (sources.length) {
    const sourceBox = document.createElement("div");
    sourceBox.className = "sources";
    const title = document.createElement("strong");
    title.textContent = "Sources";
    const list = document.createElement("ul");
    sources.forEach((source) => {
      const item = document.createElement("li");
      item.textContent = source;
      list.append(item);
    });
    sourceBox.append(title, list);
    bubble.append(sourceBox);
  }

  row.append(bubble);
  messages.append(row);
  messages.scrollTop = messages.scrollHeight;
  return row;
}

async function askQuestion(question) {
  const cleanQuestion = question.trim();
  if (!cleanQuestion || askButton.disabled) return;

  emptyChat.classList.add("is-hidden");
  monument.classList.add("is-hidden");
  addMessage(cleanQuestion, "user");
  questionInput.value = "";
  askButton.disabled = true;
  askButton.querySelector("span").textContent = "Wait...";
  const thinking = addMessage("Thinking...", "assistant");
  thinking.querySelector(".bubble").classList.add("thinking");

  const csrfToken = form.querySelector("[name=csrfmiddlewaretoken]").value;
  try {
    const response = await fetch("/ask/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-CSRFToken": csrfToken
      },
      body: JSON.stringify({ question: cleanQuestion })
    });

    if (!response.ok) throw new Error("Request failed");
    const result = await response.json();
    thinking.remove();
    addMessage(result.answer || "I couldn't find an answer for that question.", "assistant", Array.isArray(result.sources) ? result.sources : []);
  } catch (error) {
    thinking.remove();
    addMessage("Sorry, I couldn't get an answer right now. Please check your connection and try again.", "assistant");
  } finally {
    askButton.disabled = false;
    askButton.querySelector("span").textContent = "Ask";
    questionInput.focus();
  }
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  askQuestion(questionInput.value);
});

questionInput.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    form.requestSubmit();
  }
});

document.querySelectorAll(".example-question").forEach((button) => {
  button.addEventListener("click", () => askQuestion(button.textContent));
});
