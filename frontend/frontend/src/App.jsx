import { useState } from "react";
import "./App.css";

function App() {
  const [text, setText] = useState("");
  const [summary, setSummary] = useState("");
  const [loading, setLoading] = useState(false);

  const generateSummary = async () => {
    if (!text.trim()) {
      alert("Please enter text first!");
      return;
    }

    setLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:5000/summarize", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ text }),
      });

      const data = await response.json();
      setSummary(data.summary);
    } catch (error) {
      alert("Backend not connected!");
    }

    setLoading(false);
  };

  const copyText = () => {
    navigator.clipboard.writeText(summary);
    alert("Copied!");
  };

  return (
    <div className="container">
      <h1>🧠 AI Text Summarizer</h1>

      <textarea
        placeholder="Paste your article here..."
        value={text}
        onChange={(e) => setText(e.target.value)}
      />

      <p>Characters: {text.length}</p>

      <button onClick={generateSummary}>
        {loading ? "Generating..." : "Generate Summary"}
      </button>

      {summary && (
        <div className="card">
          <h3>Summary</h3>
          <p>{summary}</p>
          <button onClick={copyText}>Copy</button>
        </div>
      )}
    </div>
  );
}

export default App;