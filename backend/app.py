from flask import Flask, render_template
from routes.analyze_code import analyze_code_bp
from routes.submit_practice import submit_practice_bp
from routes.chat import chat_bp

app = Flask(__name__)

# Register blueprints correctly
app.register_blueprint(analyze_code_bp, url_prefix="/analyze")  # Correct prefix
app.register_blueprint(submit_practice_bp, url_prefix="/practice")
app.register_blueprint(chat_bp, url_prefix="/chat")

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
=======
from flask import Flask, render_template
from routes.analyze_code import analyze_code_bp
from routes.submit_practice import submit_practice_bp
from routes.chat import chat_bp

app = Flask(__name__)

# Register blueprints correctly
app.register_blueprint(analyze_code_bp, url_prefix="/analyze")  # Correct prefix
app.register_blueprint(submit_practice_bp, url_prefix="/practice")
app.register_blueprint(chat_bp, url_prefix="/chat")

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
>>>>>>> cab66271f41ffd41f9bc00ff9da8df226744524b
    app.run(debug=True)