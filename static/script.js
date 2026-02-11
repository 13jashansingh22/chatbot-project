const msgInput = document.getElementById("msg");
const chatBox = document.getElementById("chat-box");
const sendBtn = document.getElementById("send-btn");

async function sendMessage() {
  const msg = msgInput.value.trim();
  if (!msg) return;

  appendMessage(msg, "user");
  msgInput.value = "";
  sendBtn.disabled = true;

  const typing = appendMessage("Bot is typing...", "bot", true);

  try {
    const res = await fetch("/get", {
      method: "POST",
      body: new URLSearchParams({ msg }),
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
    });
    const data = await res.json();
    typing.remove();
    appendMessage(data.response, "bot");
  } catch (error) {
    typing.remove();
    appendMessage("⚠️ Server error. Try again.", "bot");
  } finally {
    sendBtn.disabled = false;
  }
}

function appendMessage(text, sender, typing = false) {
  const div = document.createElement("div");
  div.classList.add("message", sender);
  div.innerText = text;
  chatBox.appendChild(div);
  chatBox.scrollTo({ top: chatBox.scrollHeight, behavior: "smooth" });
  return div;
}

sendBtn.addEventListener("click", sendMessage);
msgInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    sendMessage();
  }
});
