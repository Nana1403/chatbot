from flask import Flask, request, render_template
from config import settings
from dotenv import load_dotenv
from flask import session
from fpdf import FPDF
from pydantic import ValidationError
from config import ChatRequest, ChatResponse
from flask import send_file
from llm_service import llm
load_dotenv() 


main = Flask(__name__)

main.secret_key = settings.SECRET_SESSION_KEY

@main.route("/", methods=["GET","POST"])
def homepage():
    return render_template("homepage.html") 


@main.route("/chat", methods=["GET", "POST"])
def ask():
    if request.method == "GET":
         return render_template("homepage.html")
    try:
        chat_request = ChatRequest(
                user_question=request.form.get("user_qn", "").strip()
            )
        
        answer = llm(chat_request.user_question)

        chat_response = ChatResponse(answer=answer)

        if "chat" not in session:
            session["chat"] = []
        
        entry = {
                "user": chat_request.user_question,
                "chat": chat_response.answer
            }
        
        chat_history= session["chat"]
        chat_history.append(entry)
        session["chat"] = chat_history
        
    except ValidationError:
        chat_history = session.get("chat", [])

        return render_template(
            "homepage.html",
            chat=chat_history,
            error="Please enter a question."
        )

    return render_template("homepage.html", chat=chat_history)

@main.route("/view_history", methods=["GET", "POST"])
def view_history():
    chat = session.get("chat", [])
    
    action = request.form.get("save")

    if action == "save_pdf":
       pdf = FPDF()
       pdf.add_page()

       pdf.set_auto_page_break(auto=True, margin=15)
       pdf.set_font("Helvetica", size=10)

       for message in chat:
           line = f"USER:{message['user']}\n BOT: {message['chat']}"
           safe_line = line.replace("’", "'").replace("“", '"').replace("”", '"')
           pdf.multi_cell(0, 10, txt=safe_line)
           pdf.ln(2) 
   
       pdf.output("chat_file.pdf")   

       return send_file("chat_file.pdf", as_attachment=True)

    return render_template("viewhistory.html", chat=chat)

if __name__ == "__main__":
    main.run(debug=True)


