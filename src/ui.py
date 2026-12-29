#from fastapi import APIRouter
#from fastapi.responses import HTMLResponse

# router = APIRouter()

# PAGE = """
# <!doctype html>
# <meta charset="utf-8">
# <title>Sai Chatbot</title>
# <style>
#   body { font-family: sans-serif; background: #eef1f5; color: #111; margin: 0; }
#   main { max-width: 600px; margin: 20px auto; background: white; padding: 16px; border-radius: 12px; }
#   #log { height: 60vh; overflow-y: auto; display: flex; flex-direction: column; gap: 8px; }
#   .msg { padding: 10px 14px; border-radius: 12px; max-width: 80%; white-space: pre-wrap; }
#   .bot { background: #e9e9ee; align-self: flex-start; }
#   .you { background: #2563eb; color: white; align-self: flex-end; }
#   form { display: flex; gap: 8px; margin-top: 12px; }
#   input { flex: 1; padding: 12px; font-size: 16px; }
#   button { padding: 12px 20px; background: #2563eb; color: white; border: 0; border-radius: 8px; }
# </style>
# <main>
#   <h2>Sai Chatbot</h2>
#   <div id="log"><div class="msg bot">Hi! Ask me anything.</div></div>
#   <form id="form">
#     <input id="box" placeholder="Type your message here" autocomplete="off" required>
#     <button>Send</button>
#   </form>
# </main>
# <script>
#   const log = document.getElementById("log");
#   const box = document.getElementById("box");
#   function add(text, who) {
#     const d = document.createElement("div");
#     d.className = "msg " + who;
#     d.textContent = text;
#     log.appendChild(d);
#     log.scrollTop = log.scrollHeight;
#     return d;
#   }
#   document.getElementById("form").onsubmit = async (e) => {
#     e.preventDefault();
#     const query = box.value;
#     box.value = "";
#     add(query, "you");
#     const bot = add("Thinking...", "bot");
#     try {
#       const res = await fetch("/chat", {
#         method: "POST",
#         headers: {"Content-Type": "application/json"},
#         body: JSON.stringify({query})
#       });
#       if (!res.ok) throw new Error("server error " + res.status);
#       bot.textContent = (await res.json()).response;
#     } catch (err) {
#       bot.textContent = "Error: " + err.message;
#     }
#     log.scrollTop = log.scrollHeight;
#   };
# </script>
# """

# @router.get("/ui", response_class=HTMLResponse)
# def ui():
#     return PAGE
