from flask import Flask, request, jsonify
from chatbot import get_answer

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Shop Help</title>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;700&display=swap" rel="stylesheet">
<style>
  * { box-sizing: border-box; margin: 0; }
  body { font-family: Outfit, Arial, sans-serif; background: #123c3a; min-height: 100vh;
         display: flex; justify-content: center; align-items: center; padding: 16px; }
  .app { width: 100%; max-width: 440px; height: 90vh; max-height: 700px; background: #f3f7f6;
         border-radius: 22px; overflow: hidden; display: flex; flex-direction: column;
         box-shadow: 0 24px 60px rgba(0,0,0,.35); }
  header { background: #ffc43d; color: #123c3a; padding: 20px 22px; }
  h1 { font-size: 24px; }
  #chat { flex: 1; overflow-y: auto; padding: 18px; display: flex; flex-direction: column; gap: 10px; }
  .msg { max-width: 82%; padding: 11px 15px; border-radius: 18px; line-height: 1.45; }
  .bot { background: white; color: #1d2b2a; align-self: flex-start; border-bottom-left-radius: 4px; }
  .you { background: #146c66; color: white; align-self: flex-end; border-bottom-right-radius: 4px; }
  .chips { display: flex; flex-wrap: wrap; gap: 8px; padding: 0 18px 12px; }
  .chips button { background: white; color: #146c66; border: 1px solid #146c66; font-size: 14px; padding: 7px 13px; }
  button { font: inherit; border: 0; border-radius: 30px; cursor: pointer; }
  form { display: flex; gap: 8px; padding: 14px; background: white; }
  input { flex: 1; min-width: 0; font: inherit; padding: 12px 16px; border: 1px solid #cddbd9; border-radius: 30px; }
  form button { background: #146c66; color: white; padding: 0 22px; font-weight: 500; }
  input:focus, button:focus-visible { outline: 3px solid #ffc43d; }
</style>
</head>
<body>
<main class="app">
  <header>
    <h1>Shop Help</h1>
    <p>Ask about orders, delivery and refunds</p>
  </header>
  <div id="chat"></div>
  <div class="chips">
    <button>How can I track my order?</button>
    <button>What are your delivery charges?</button>
    <button>What is your return policy?</button>
  </div>
  <form id="form">
    <input id="msg" placeholder="Type your question" autocomplete="off" required>
    <button>Send</button>
  </form>
</main>
<script>
  const chat = document.getElementById("chat");
  const msg = document.getElementById("msg");

  function addMessage(text, type) {
    const p = document.createElement("p");
    p.className = "msg " + type;
    p.textContent = text;
    chat.appendChild(p);
    chat.scrollTop = chat.scrollHeight;
  }

  async function ask(question) {
    addMessage(question, "you");
    const res = await fetch("/ask", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question: question })
    });
    const data = await res.json();
    addMessage(data.answer, "bot");
  }

  document.getElementById("form").onsubmit = (e) => {
    e.preventDefault();
    ask(msg.value);
    msg.value = "";
  };

  document.querySelectorAll(".chips button").forEach((chip) => {
    chip.onclick = () => ask(chip.textContent);
  });

  addMessage("Hello! How can I help you today?", "bot");
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return PAGE

@app.route("/ask", methods=["POST"])
def ask():
    return jsonify(answer=get_answer(request.json["question"]))

if __name__ == "__main__":
    app.run(debug=True)