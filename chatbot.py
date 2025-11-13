from flask import Flask, render_template, request, jsonify
from langchain_openai import ChatOpenAI
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.messages import HumanMessage, AIMessage

app = Flask(__name__)

llm = ChatOpenAI(model='gpt-4o-mini', temperature=0.7)
history = InMemoryChatMessageHistory()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get('message')
    if user_input:
        history.add_message(HumanMessage(content=user_input))
        response = llm.invoke(history.messages)
        bot_reply = response.content
        history.add_message(AIMessage(content=bot_reply))
        return jsonify({'reply': bot_reply})
    return jsonify({'reply': 'No message received'})

@app.route('/clear', methods=['POST'])
def clear_history():
    history.clear()
    return jsonify({'status': 'Chat history cleared'})

if __name__ == '__main__':
    app.run(debug=True)
