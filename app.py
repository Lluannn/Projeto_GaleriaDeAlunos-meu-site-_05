from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')  # Puxa o arquivo index.html da pasta templates


app.run(debug=True)
