from flask import Flask
from flask import render_template


app = Flask(__name__)

@app.route('/')
def index():
    # add code here to fetch the job posts from a file
    # read the data
    blog_data = open("Data/Data.json", "r")
    blog_posts = blog_data.read()
    #print(blog_posts[0])
        return render_template('index.html', posts=blog_posts)


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
