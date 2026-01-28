import http from 'http';

function checkOllama() {
  console.log("🟢 Phase 2: Link - Verifying Ollama Connection...");

  const options = {
    hostname: 'localhost',
    port: 11434,
    path: '/api/tags',
    method: 'GET',
  };

  const req = http.request(options, (res) => {
    let data = '';

    res.on('data', (chunk) => {
      data += chunk;
    });

    res.on('end', () => {
      if (res.statusCode === 200) {
        try {
          const json = JSON.parse(data);
          const models = json.models.map(m => m.name);
          console.log("✅ Connection Successful!");
          console.log("📋 Available Models:", models.join(', '));

          const targetModel = "llama3.2:latest";
          // Check for llama3.2 (ignoring tag if just llama3.2 is passed, but exact match usually needs tag)
          // Adjusting check to be loose
          const hasModel = models.some(m => m.includes("llama3.2"));

          if (hasModel) {
             console.log(`✅ Target model 'llama3.2' found.`);
             testGeneration();
          } else {
             console.error(`❌ Target model 'llama3.2' NOT found. Please run: ollama pull llama3.2`);
          }

        } catch (e) {
          console.error("❌ Error parsing response:", e.message);
        }
      } else {
        console.error(`❌ Server returned status: ${res.statusCode}`);
      }
    });
  });

  req.on('error', (e) => {
    console.error(`❌ Connection Failed: ${e.message}`);
    console.error("👉 Is Ollama running? (Start it with 'ollama serve' or the desktop app)");
  });

  req.end();
}

function testGeneration() {
    console.log("\n🧪 Testing Generation Handshake (Simple Prompt)...");
    const payload = JSON.stringify({
        model: "llama3.2",
        prompt: "Say 'Hello, I am ready' if you can hear me.",
        stream: false
    });

    const options = {
        hostname: 'localhost',
        port: 11434,
        path: '/api/generate',
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'Content-Length': payload.length
        }
    };

    const req = http.request(options, (res) => {
        let data = '';
        res.on('data', (chunk) => data += chunk);
        res.on('end', () => {
             if (res.statusCode === 200) {
                 const response = JSON.parse(data);
                 console.log("🤖 Model Response:", response.response);
                 console.log("✅ Handshake Complete. Link is Verified.");
             } else {
                 console.error(`❌ Generation Failed: ${res.statusCode}`);
                 console.error(data);
             }
        });
    });
    
    req.on('error', (e) => console.error(`❌ Generation Request Failed: ${e.message}`));
    req.write(payload);
    req.end();
}

checkOllama();
