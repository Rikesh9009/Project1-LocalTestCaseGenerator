import { generateTestCases } from './ollamaService.js';

const messagesDiv = document.getElementById('messages');
const codeInput = document.getElementById('code-input');
const sendBtn = document.getElementById('send-btn');

// Configure marked for better manual test case rendering
marked.setOptions({
    breaks: true,
    gfm: true
});


function appendMessage(role, text) {
    const div = document.createElement('div');
    div.className = `message ${role}`;

    if (role === 'ai') {
        div.innerHTML = marked.parse(text);
        div.querySelectorAll('pre code').forEach((block) => {
            hljs.highlightElement(block);
            addCopyButton(block);
        });
    } else {
        div.textContent = text;
    }

    messagesDiv.appendChild(div);
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
    return div;
}

function addCopyButton(codeBlock) {
    const pre = codeBlock.parentElement;
    pre.style.position = 'relative';

    const button = document.createElement('button');
    button.className = 'copy-btn';
    button.textContent = 'Copy';

    button.addEventListener('click', () => {
        navigator.clipboard.writeText(codeBlock.innerText);
        button.textContent = 'Copied!';
        setTimeout(() => button.textContent = 'Copy', 2000);
    });

    pre.appendChild(button);
}



sendBtn.addEventListener('click', async () => {
    const text = codeInput.value.trim();
    if (!text) return;

    // User Message
    appendMessage('user', text);
    codeInput.value = '';
    sendBtn.disabled = true;

    // AI Message Placeholder
    const aiMessageDiv = appendMessage('ai', 'Thinking...');
    let fullResponse = '';

    await generateTestCases(
        text,
        (chunk) => {
            // On Chunk
            if (fullResponse === '') {
                aiMessageDiv.textContent = ''; // Clear "Thinking..."
            }
            fullResponse += chunk;
            aiMessageDiv.innerHTML = marked.parse(fullResponse);
            aiMessageDiv.querySelectorAll('pre code').forEach((block) => {
                hljs.highlightElement(block);
                addCopyButton(block);
            });

            messagesDiv.scrollTop = messagesDiv.scrollHeight;

        },
        (error) => {
            // On Error
            aiMessageDiv.textContent += `\n[Error: ${error}]`;
            aiMessageDiv.style.color = 'red';
            sendBtn.disabled = false;
        },
        () => {
            // On Complete
            sendBtn.disabled = false;
        }
    );
});
