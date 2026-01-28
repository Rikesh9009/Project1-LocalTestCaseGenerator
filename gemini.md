# Project Constitution (gemini.md)

## Data Schemas

### Core Entities

#### 1. ChatMessage
*Represents a single message in the UI.*
```typescript
interface ChatMessage {
  id: string;
  role: 'user' | 'assistant' | 'system';
  content: string; // The raw text (input code or generated test cases)
  timestamp: number;
}
```

#### 2. GeneratorConfig
*Configuration for the Ollama request.*
```typescript
interface GeneratorConfig {
  model: "llama3.2"; // Fixed as per requirements
  baseUrl: string;   // Default: http://localhost:11434
  template: string;  // The system prompt/template stored in code
  stream: boolean;   // Default: true for chat experience
}
```

#### 3. LLMRequest (Ollama Protocol)
*Payload sent to Ollama API.*
```typescript
interface OllamaRequest {
  model: string;
  prompt: string;
  system?: string; // We will inject the "proper Template" here
  stream?: boolean;
}
```


## Behavioral Rules
<!-- Define behavioral rules here -->


## Architectural Invariants (A.N.T.)

### Layer 1: The Trigger (UI/Interaction)
*   **Role:** Handles user input and displays results. Pure presentation.
*   **Components:**
    *   `index.html`: Main container structure.
    *   `style.css`: Visual design (Glassmorphism, Dark Mode).
    *   `app.js`: UI logic and DOM manipulation.
*   **State:** Local DOM state.

### Layer 2: The Logic (Navigation/State)
*   **Role:** Orchestrates the app. Bridges the UI and the Data layer.
*   **Components:**
    *   `app.js` (Logic Section):
        *   Manages the chat history array.
        *   Injects the "proper Template".
        *   Handles loading states.

### Layer 3: The Action (Data/Service)
*   **Role:** Raw communication with the outside world (Ollama).
*   **Components:**
    *   `app.js` (Service Section):
        *   `fetch('http://localhost:11434/api/generate')`
        *   **CRITICAL:** User must run Chrome with CORS disabled OR we must use a Python proxy if Ollama CORS is strict.
        *   *Better approach:* We will assume Ollama allows CORS or we provide a simple Python proxy script (`server.py`).


