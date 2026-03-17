from flask import Flask, render_template, request
from nltk.chat.util import Chat, reflections

app = Flask(__name__)

# Simple chatbot pairs
pairs = [
    [r"(hi|hello)", ["Hello! How can I help you?"]],
    [r"(courses)", ["We offer B.E, B.Tech, MBA and M.E programs."]],
    [r"(library)", ["Library is open from 8 AM to 8 PM."]],
    [r"(hostel)", ["Yes, hostel facilities are available for boys and girls."]],
    [r"(placements)", ["Top companies visit our campus every year."]],
    [r"(.*)", ["Sorry, I don't understand. Please ask something else."]]
]

chatbot = Chat(pairs, reflections)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get")
def get_bot_response():
    userText = request.args.get('msg')
    return chatbot.respond(userText)

if __name__ == "__main__":
    app.run(debug=True)