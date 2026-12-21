<<<<<<< HEAD
// Upload File Handler
// ===============================
document.getElementById("fileUpload").addEventListener("change", function () {
    const files = this.files;
    const textarea = document.getElementById("codeInput");

    if (files.length === 0) return;

    for (let i = 0; i < files.length; i++) {
        const file = files[i];

        if (
            file.type.startsWith("text/") ||
            /\.(js|html|css|py|json)$/i.test(file.name)
        ) {
            const reader = new FileReader();

            reader.onload = function (e) {
                textarea.value += `\n\n----- ${file.name} -----\n`;
                textarea.value += e.target.result;
                textarea.value += `\n----- End of ${file.name} -----\n`;
            };

            reader.readAsText(file);
        } else {
            textarea.value += `\n[File Uploaded: ${file.name}]`;
        }
    }

    this.value = "";
});


// ===============================
// Analyze Code (Fixed Version)
// ===============================
async function analyzeCode() {

    const code = document.getElementById("codeInput").value.trim();
    const responseBox = document.getElementById("codeResponse");

    if (code === "") {
        responseBox.innerHTML = "⚠ Please paste some code or upload a file.";
        return;
    }

    responseBox.innerHTML = "⏳ AI is analyzing your code...";

    try {
        const response = await fetch("/analyze/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                code: code,
                problem: "Analyze this code deeply and explain clearly."
            })
        });

        if (!response.ok) {
            const errorText = await response.text();
            responseBox.innerHTML = `❌ Backend Error:<br><pre>${escapeHTML(errorText)}</pre>`;
            return;
        }

        let data;
        try {
            data = await response.json();
        } catch (jsonError) {
            const rawText = await response.text();
            responseBox.innerHTML = `❌ Invalid JSON from server:<br><pre>${escapeHTML(rawText)}</pre>`;
            return;
        }

        const conceptText = sanitizeField(data.concept);
        const explanationText = sanitizeField(data.explanation);

        if (conceptText || explanationText) {

            let formatted = "";

            if (conceptText) {
                formatted += `
                <div class="concept-section">
                    <h3>📘 Concept</h3>
                    <p>${formatAIResponse(conceptText)}</p>
                </div>`;
            }

            if (explanationText) {
                formatted += `
                <div class="explanation-section">
                    <h3>⚠ Explanation</h3>
                    <p>${formatAIResponse(explanationText)}</p>
                </div>`;
            }

            responseBox.innerHTML = formatted;

        } else {
            responseBox.innerHTML = "⚠ Unexpected server response format.";
        }

    } catch (error) {
        responseBox.innerHTML = `❌ Network / Server Error:<br>${error.message}`;
    }
}


// ===============================
// Sanitize Field
// ===============================
function sanitizeField(value) {

    if (!value || typeof value !== "string") return "";

    const trimmed = value.trim();

    if (trimmed.startsWith("{") && trimmed.includes('"concept"')) {
        try {
            const parsed = JSON.parse(trimmed);
            return parsed.concept || parsed.explanation || trimmed;
        } catch (e) {
            return trimmed;
        }
    }

    return trimmed;
}


// ===============================
// Chat Enter Key Support
// ===============================
function handleChat(event) {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        sendChat();
    }
}


// ===============================
// Send Chat (Fixed)
// ===============================
async function sendChat() {

    const chatInput = document.getElementById("chatInput");
    const chatResponse = document.getElementById("chatResponse");

    const message = chatInput.value.trim();
    if (message === "") return;

    chatResponse.innerHTML += `<p><b>You:</b> ${escapeHTML(message)}</p>`;
    chatInput.value = "";

    try {
        const response = await fetch("/chat/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message })
        });

        if (!response.ok) {
            const errorText = await response.text();
            chatResponse.innerHTML += `<p style="color:red;">Backend Error: ${escapeHTML(errorText)}</p>`;
            return;
        }

        const data = await response.json();

        if (data.reply) {
            chatResponse.innerHTML += `<p><b>AI:</b> ${formatAIResponse(data.reply)}</p>`;
        } else {
            chatResponse.innerHTML += `<p style="color:red;">Invalid AI response format.</p>`;
        }

        chatResponse.scrollTop = chatResponse.scrollHeight;

    } catch (error) {
        chatResponse.innerHTML += `<p style="color:red;">Network Error: ${error.message}</p>`;
    }
}


// ===============================
// Format AI Text Cleanly
// ===============================
function formatAIResponse(text) {

    if (!text) return "";

    const safeText = escapeHTML(text);

    return safeText
        .replace(/\n/g, "<br>")
        .replace(/\*\*(.*?)\*\*/g, "<b>$1</b>")
        .replace(/`(.*?)`/g, "<code>$1</code>");
}


// ===============================
// Prevent XSS Injection
// ===============================
function escapeHTML(str) {
    return str
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;");
=======
// Upload File Handler
// ===============================
document.getElementById("fileUpload").addEventListener("change", function () {
    const files = this.files;
    const textarea = document.getElementById("codeInput");

    if (files.length === 0) return;

    for (let i = 0; i < files.length; i++) {
        const file = files[i];

        if (
            file.type.startsWith("text/") ||
            /\.(js|html|css|py|json)$/i.test(file.name)
        ) {
            const reader = new FileReader();

            reader.onload = function (e) {
                textarea.value += `\n\n----- ${file.name} -----\n`;
                textarea.value += e.target.result;
                textarea.value += `\n----- End of ${file.name} -----\n`;
            };

            reader.readAsText(file);
        } else {
            textarea.value += `\n[File Uploaded: ${file.name}]`;
        }
    }

    this.value = "";
});


// ===============================
// Analyze Code (Fixed Version)
// ===============================
async function analyzeCode() {

    const code = document.getElementById("codeInput").value.trim();
    const responseBox = document.getElementById("codeResponse");

    if (code === "") {
        responseBox.innerHTML = "⚠ Please paste some code or upload a file.";
        return;
    }

    responseBox.innerHTML = "⏳ AI is analyzing your code...";

    try {
        const response = await fetch("/analyze/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                code: code,
                problem: "Analyze this code deeply and explain clearly."
            })
        });

        if (!response.ok) {
            const errorText = await response.text();
            responseBox.innerHTML = `❌ Backend Error:<br><pre>${escapeHTML(errorText)}</pre>`;
            return;
        }

        let data;
        try {
            data = await response.json();
        } catch (jsonError) {
            const rawText = await response.text();
            responseBox.innerHTML = `❌ Invalid JSON from server:<br><pre>${escapeHTML(rawText)}</pre>`;
            return;
        }

        const conceptText = sanitizeField(data.concept);
        const explanationText = sanitizeField(data.explanation);

        if (conceptText || explanationText) {

            let formatted = "";

            if (conceptText) {
                formatted += `
                <div class="concept-section">
                    <h3>📘 Concept</h3>
                    <p>${formatAIResponse(conceptText)}</p>
                </div>`;
            }

            if (explanationText) {
                formatted += `
                <div class="explanation-section">
                    <h3>⚠ Explanation</h3>
                    <p>${formatAIResponse(explanationText)}</p>
                </div>`;
            }

            responseBox.innerHTML = formatted;

        } else {
            responseBox.innerHTML = "⚠ Unexpected server response format.";
        }

    } catch (error) {
        responseBox.innerHTML = `❌ Network / Server Error:<br>${error.message}`;
    }
}


// ===============================
// Sanitize Field
// ===============================
function sanitizeField(value) {

    if (!value || typeof value !== "string") return "";

    const trimmed = value.trim();

    if (trimmed.startsWith("{") && trimmed.includes('"concept"')) {
        try {
            const parsed = JSON.parse(trimmed);
            return parsed.concept || parsed.explanation || trimmed;
        } catch (e) {
            return trimmed;
        }
    }

    return trimmed;
}


// ===============================
// Chat Enter Key Support
// ===============================
function handleChat(event) {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        sendChat();
    }
}


// ===============================
// Send Chat (Fixed)
// ===============================
async function sendChat() {

    const chatInput = document.getElementById("chatInput");
    const chatResponse = document.getElementById("chatResponse");

    const message = chatInput.value.trim();
    if (message === "") return;

    chatResponse.innerHTML += `<p><b>You:</b> ${escapeHTML(message)}</p>`;
    chatInput.value = "";

    try {
        const response = await fetch("/chat/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message })
        });

        if (!response.ok) {
            const errorText = await response.text();
            chatResponse.innerHTML += `<p style="color:red;">Backend Error: ${escapeHTML(errorText)}</p>`;
            return;
        }

        const data = await response.json();

        if (data.reply) {
            chatResponse.innerHTML += `<p><b>AI:</b> ${formatAIResponse(data.reply)}</p>`;
        } else {
            chatResponse.innerHTML += `<p style="color:red;">Invalid AI response format.</p>`;
        }

        chatResponse.scrollTop = chatResponse.scrollHeight;

    } catch (error) {
        chatResponse.innerHTML += `<p style="color:red;">Network Error: ${error.message}</p>`;
    }
}


// ===============================
// Format AI Text Cleanly
// ===============================
function formatAIResponse(text) {

    if (!text) return "";

    const safeText = escapeHTML(text);

    return safeText
        .replace(/\n/g, "<br>")
        .replace(/\*\*(.*?)\*\*/g, "<b>$1</b>")
        .replace(/`(.*?)`/g, "<code>$1</code>");
}


// ===============================
// Prevent XSS Injection
// ===============================
function escapeHTML(str) {
    return str
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;");
>>>>>>> cab66271f41ffd41f9bc00ff9da8df226744524b
}