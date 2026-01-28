// pinaka-gpt/ui/static/js/main.js

document.addEventListener('DOMContentLoaded', () => {

    // Tab switching logic
    window.openTab = function(event, tabName) {
        const tabcontent = document.getElementsByClassName("tab-content");
        for (let i = 0; i < tabcontent.length; i++) {
            tabcontent[i].style.display = "none";
            tabcontent[i].classList.remove("active");
        }

        const tablinks = document.getElementsByClassName("tab-link");
        for (let i = 0; i < tablinks.length; i++) {
            tablinks[i].classList.remove("active");
        }

        document.getElementById(tabName).style.display = "block";
        document.getElementById(tabName).classList.add("active");
        event.currentTarget.classList.add("active");
    }

    // Initialize first tab
    document.querySelector('.tab-link').click();


    // ===============================
    // CHAT FUNCTIONALITY
    // ===============================

   const chatSendBtn = document.getElementById('chat-send-btn');
const chatPrompt = document.getElementById('chat-prompt');
const chatMessages = document.querySelector('.chat-messages');
const clearChatBtn = document.getElementById('clear-chat-btn');

chatSendBtn.addEventListener('click', async () => {
    const prompt = chatPrompt.value.trim();
    if (!prompt) return;

    addMessage(prompt, 'user');
    chatPrompt.value = '';

    // Show typing bubble
    const typingBubble = addTypingIndicator();

    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ prompt: prompt }),
        });

        const data = await response.json();

        // Remove typing bubble
        typingBubble.remove();

        // Show actual response
        addMessage(data.response, 'bot');

    } catch (error) {
        typingBubble.remove();
        addMessage("Something went wrong.", "bot");
    }
});

function addMessage(text, sender) {
    const message = document.createElement('div');
    message.classList.add('message', `${sender}-message`);

    const icon = document.createElement('i');
    icon.classList.add('fas');
    icon.classList.add(sender === 'user' ? 'fa-user' : 'fa-robot');

    const content = document.createElement('div');
    content.innerHTML = marked.parse(text);

    if (sender === 'user') {
        message.appendChild(content);
        message.appendChild(icon);
    } else {
        message.appendChild(icon);
        message.appendChild(content);
    }

    chatMessages.appendChild(message);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    return message;
}



function addTypingIndicator() {
    const message = document.createElement('div');
    message.classList.add('message', 'bot-message', 'typing');

    const icon = document.createElement('i');
    icon.classList.add('fas', 'fa-robot');

    const content = document.createElement('div');
    content.innerHTML = `<span class="typing-dots">Typing<span>.</span><span>.</span><span>.</span></span>`;

    message.appendChild(icon);
    message.appendChild(content);

    chatMessages.appendChild(message);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    return message;
}

    // ===============================
    // CLEAR CHAT (with confirmation)
    // ===============================

    if (clearChatBtn) {
        clearChatBtn.addEventListener('click', () => {
            const confirmClear = confirm("Clear entire chat history?");
            if (confirmClear) {
                chatMessages.innerHTML = '';
            }
        });
    }


    // ===============================
    // SUMMARIZATION
    // ===============================

    const summarizeBtn = document.getElementById('summarize-btn');
    const summarizeText = document.getElementById('summarize-text');
    const summaryOutput = document.getElementById('summary-output');

    summarizeBtn.addEventListener('click', async () => {
        const text = summarizeText.value;
        if (!text) return;

        summaryOutput.textContent = 'Summarizing...';

        const response = await fetch('/api/summarize', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text: text }),
        });

        const data = await response.json();
        summaryOutput.textContent = data.summary;
    });


    // ===============================
    // FILE SUMMARIZATION
    // ===============================

    const fileSummarizeBtn = document.getElementById('file-summarize-btn');
    const fileInput = document.getElementById('file-input');
    const fileSummaryOutput = document.getElementById('file-summary-output');

    fileSummarizeBtn.addEventListener('click', async () => {
        const file = fileInput.files[0];
        if (!file) return;

        fileSummaryOutput.textContent = 'Summarizing file...';

        const formData = new FormData();
        formData.append('file', file);

        const response = await fetch('/api/summarize-file', {
            method: 'POST',
            body: formData,
        });

        const data = await response.json();
        fileSummaryOutput.textContent = data.summary;
    });


    // ===============================
    // TRANSLATION
    // ===============================

    const translateBtn = document.getElementById('translate-btn');
    const translateText = document.getElementById('translate-text');
    const targetLanguage = document.getElementById('target-language');
    const translationOutput = document.getElementById('translation-output');

    translateBtn.addEventListener('click', async () => {
        const text = translateText.value;
        const language = targetLanguage.value;
        if (!text) return;

        translationOutput.textContent = 'Translating...';

        const response = await fetch('/api/translate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text: text, language: language }),
        });

        const data = await response.json();
        translationOutput.textContent = data.translated_text;
    });


    // ===============================
    // OCR
    // ===============================

    const ocrBtn = document.getElementById('ocr-btn');
    const ocrImageInput = document.getElementById('ocr-image-input');
    const ocrOutput = document.getElementById('ocr-output');

    ocrBtn.addEventListener('click', async () => {
        const file = ocrImageInput.files[0];
        if (!file) return;

        ocrOutput.textContent = 'Processing image...';

        const formData = new FormData();
        formData.append('file', file);

        const response = await fetch('/api/ocr-summarize', {
            method: 'POST',
            body: formData,
        });

        const data = await response.json();
        ocrOutput.innerHTML = `
            <strong>Extracted Text:</strong><br>${data.text}
            <br><br>
            <strong>Summary:</strong><br>${data.summary}
        `;
    });


    // ===============================
    // CODE EXPLAINER
    // ===============================

    const codeExplainBtn = document.getElementById('code-explain-btn');
    const codeInput = document.getElementById('code-input');
    const codeExplanationOutput = document.getElementById('code-explanation-output');

    codeExplainBtn.addEventListener('click', async () => {
        const code = codeInput.value;
        if (!code) return;

        codeExplanationOutput.textContent = 'Analyzing code...';

        const response = await fetch('/api/explain-code', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ code: code }),
        });

        const data = await response.json();
        codeExplanationOutput.textContent = data.explanation;
    });


    // ===============================
    // RAG
    // ===============================

    const ragBtn = document.getElementById('rag-btn');
    const ragFilesInput = document.getElementById('rag-files-input');
    const ragQueryInput = document.getElementById('rag-query-input');
    const ragOutput = document.getElementById('rag-output');

    ragBtn.addEventListener('click', async () => {
        const files = ragFilesInput.files;
        const query = ragQueryInput.value;

        if (files.length === 0 || !query) {
            ragOutput.textContent = 'Please select files and enter a query.';
            return;
        }

        ragOutput.textContent = 'Thinking...';

        const formData = new FormData();
        for (const file of files) {
            formData.append('files', file);
        }
        formData.append('query', query);

        const response = await fetch('/api/rag-query', {
            method: 'POST',
            body: formData,
        });

        const data = await response.json();
        ragOutput.textContent = data.answer;
    });

});
