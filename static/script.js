function formatText(text) {
    return text
        .replace(/\n/g, "<br>")
        .replace(/\*\*(.*?)\*\*/g, "<b>$1</b>");
}

function addMessage(sender, text) {
    const chatbox = document.getElementById("chatbox");

    const msg = document.createElement("div");
    msg.classList.add("message", sender);
    msg.innerHTML = formatText(text);

    chatbox.appendChild(msg);

    chatbox.scrollTop = chatbox.scrollHeight;
}

/* SEND MESSAGE */
async function sendMessage() {
    const input = document.getElementById("user-input");
    const typing = document.getElementById("typing");

    const message = input.value.trim();
    if (!message) return;

    addMessage("user", message);
    input.value = "";

    typing.classList.remove("hidden");

    try {
        const res = await fetch(`/chat?message=${encodeURIComponent(message)}`);
        const data = await res.json();

        typing.classList.add("hidden");
        addMessage("bot", data.response);

    } catch (err) {
        typing.classList.add("hidden");
        addMessage("bot", "Error connecting to server");
    }
}

// ENTER KEY FIX 
document.addEventListener("DOMContentLoaded", function () {
    const input = document.getElementById("user-input");

    input.addEventListener("keydown", function (e) {
        if (e.key === "Enter") {
            e.preventDefault();
            sendMessage();
        }
    });
});

 //CLEAR CHAT 
function clearChat() {
    document.getElementById("chatbox").innerHTML =
        '<div class="message bot">Hi, how can I help you!</div>';
}