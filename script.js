const API_URL = "http://127.0.0.1:8000/chat"; // change if deployed

function appendMessage(text, sender) {
    const chatBox = document.getElementById("chat-box");

    const msg = document.createElement("div");
    msg.classList.add("message", sender);
    msg.innerText = text;

    chatBox.appendChild(msg);
    chatBox.scrollTop = chatBox.scrollHeight;
}

async function sendMessage() {
    const input = document.getElementById("user-input");
    const userText = input.value.trim();

    if (!userText) return;

    appendMessage(userText, "user");
    input.value = "";

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ query: userText })
        });

        const data = await response.json();

        appendMessage(data.output, "bot");

    } catch (error) {
        appendMessage("Error connecting to server", "bot");
        console.error(error);
    }
}