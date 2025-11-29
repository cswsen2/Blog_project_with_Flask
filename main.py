from flask import Flask, render_template
import requests

app = Flask(__name__)

@app.route('/')
def home():
    response = requests.get("https://api.npoint.io/c790b4d5cab58020d391")
    all_posts = response.json()
    return render_template("index.html",posts=all_posts)

@app.route('/post/<post_id>')
def get_post(post_id):
    response = requests.get("https://api.npoint.io/c790b4d5cab58020d391")
    all_posts = response.json()
    return render_template("post.html", post_id=post_id,posts=all_posts)

if __name__ == "__main__":
    app.run(debug=True)
