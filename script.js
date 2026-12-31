// Change this URL if your backend is running on a different host or port.
    const CHAT_ENDPOINT = "http://127.0.0.1:8000/chat";
    const form = document.querySelector("#chat-form");
    const input = document.querySelector("#message-input");
    const messages = document.querySelector("#messages");
    const sendButton = document.querySelector("#send-button");
    const messageHistory = [];

    function addMessage(text, kind) {
      const bubble = document.createElement("div");
      bubble.className = `message ${kind}`;
      bubble.textContent = text;
      messages.appendChild(bubble);
      messages.scrollTop = messages.scrollHeight;
      return bubble;
    }
    
    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      const message = input.value.trim();
      if (!message) return;

      addMessage(message, "user");
      messageHistory.push({ role: "user", message });
      input.value = "";
      input.disabled = true;
      sendButton.disabled = true;
      const waiting = addMessage("Thinking…", "bot");

      try {
        const response = await fetch(CHAT_ENDPOINT, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ message_history: messageHistory })
        });
        const data = await response.json();
        if (!response.ok) throw new Error(data.detail || `Request failed (${response.status})`);
        const reply = data.reply ?? data["AI Response "] ?? "No reply was returned.";
        waiting.textContent = reply;
        messageHistory.push({ role: "assistant", message: reply });
      } catch (error) {
        messageHistory.pop();
        waiting.classList.add("error");
        waiting.textContent = `Could not reach the chatbot: ${error.message}`;
      } finally {
        input.disabled = false;
        sendButton.disabled = false;
        input.focus();
        messages.scrollTop = messages.scrollHeight;
      }
    });
