/* Connects to Local Python Proxy to avoid CORS issues */

const OLLAMA_URL = "/api/proxy";
const MODEL = "llama3.2";

// SYSTEM ROLE: Maximum discipline for Excel-style Table output
const SYSTEM_PROMPT = `
Role: Senior QA Engineer.
Task: Create a professional manual test case table.
Format: STRICT MARKDOWN TABLE.

REQUIRED COLUMNS:
| Test Case ID | Test Scenario | Test Case Description | Expected Output |

EXAMPLE FORMAT (FOLLOW THIS EXACTLY):
| Test Case ID | Test Scenario | Test Case Description | Expected Output |
| :--- | :--- | :--- | :--- |
| TC-001 | Login | Enter valid credentials | User redirected to Dashboard |

RULES:
1. START IMMEDIATELY with the header.
2. DO NOT include any conversational text before or after.
3. EVERY row must have 4 columns.
4. Use ONLY pipes (|) as borders.
5. NO AUTOMATION CODE. NO GHERKIN.
`;

export async function generateTestCases(userInput, onChunk, onError, onComplete) {
    const payload = {
        model: MODEL,
        messages: [
            { role: "system", content: SYSTEM_PROMPT },
            { role: "user", content: `Generate 10 manual test cases for: ${userInput}. Return only the markdown table.` }
        ],
        stream: true,
        options: {
            temperature: 0, // Absolute determinism
            top_p: 0.1
        }
    };

    try {
        const response = await fetch(OLLAMA_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            throw new Error(`Ollama API Error: ${response.status}`);
        }

        const reader = response.body.getReader();
        const decoder = new TextDecoder();

        while (true) {
            const { done, value } = await reader.read();
            if (done) break;

            const chunk = decoder.decode(value, { stream: true });
            const lines = chunk.split('\n');

            for (const line of lines) {
                if (!line.trim()) continue;
                try {
                    const json = JSON.parse(line);
                    if (json.message && json.message.content) {
                        onChunk(json.message.content);
                    }
                    if (json.done) {
                        onComplete();
                    }
                } catch (e) {
                    console.warn("Error parsing chunk", e);
                }
            }
        }
    } catch (err) {
        onError(err.message);
    }
}
