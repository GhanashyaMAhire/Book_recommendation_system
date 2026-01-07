from flask import Flask, render_template, request
import pickle
import numpy as np
popular_df = pickle.load(open('model/popular_books.pkl','rb'))
pt = pickle.load(open('model/pt.pkl','rb'))
books = pickle.load(open('model/books.pkl','rb'))
similarity_score = pickle.load(open('model/similarity_score.pkl','rb'))


app = Flask(__name__)

@app.route('/')
def index():
    return render_template(
        'index.html',
        book_name = list(popular_df['Book-Title'].values),
        author = list(popular_df['Book-Author'].values),
        image = list(popular_df['Image-URL-M'].values),
        votes = list(popular_df['num_ratings'].values),
        rating = list(popular_df['avg_rating'].values)
        )

@app.route('/recommend')
def recommend_ui():
    return render_template('recommend.html')

@app.route('/recommend_books', methods=['POST'])
def recommend():
    user_input = request.form.get('user_input')

        # 1️⃣ Empty input check
    if not user_input or user_input.strip() == "":
        return render_template(
            'recommend.html',
            error="⚠️ Please enter a book name to get recommendations."
        )

    # 2️⃣ Book not found check
    if user_input not in pt.index:
        return render_template(
            'recommend.html',
            error="❌ Book not found. Please try another title."
        )
    
    index = np.where(pt.index == user_input)[0][0]
    similar_items = sorted(list(enumerate(similarity_score[index])), key=lambda x:x[1], reverse= True)[1:6]

    data = []

    for i in similar_items:
        item = []
        temp_df = books[books['Book-Title'] == pt.index[i[0]]]
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Title'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Author'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Image-URL-M'].values))
        
        data.append(item)
    
    print(data)

    return render_template('recommend.html', data=data)

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == "__main__" : 
    app.run(debug=True)

