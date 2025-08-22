from flask import Flask, render_template, request
from recommender import get_recommendations

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    genre_recs, actor_recs = [], []
    movie_title = ''
    
    if request.method == 'POST':
        movie_title = request.form['movie']
        genre_recs, actor_recs = get_recommendations(movie_title)
    
    return render_template('index.html',
                           movie_title=movie_title,
                           genre_recs=genre_recs,
                           actor_recs=actor_recs)

if __name__ == '__main__':
    app.run(debug=True)
