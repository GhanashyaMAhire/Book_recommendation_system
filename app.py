from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import logging
import os
from config import get_config

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(get_config())

# Global variables for models
popular_df = None
pt = None
books = None
similarity_score = None

def load_models():
    """Load ML models with error handling"""
    global popular_df, pt, books, similarity_score
    
    try:
        config = app.config
        logger.info("Loading models...")
        
        popular_df = pickle.load(open(config['POPULAR_BOOKS_PATH'], 'rb'))
        pt = pickle.load(open(config['PT_PATH'], 'rb'))
        books = pickle.load(open(config['BOOKS_PATH'], 'rb'))
        similarity_score = pickle.load(open(config['SIMILARITY_SCORE_PATH'], 'rb'))
        
        logger.info("Models loaded successfully")
    except FileNotFoundError as e:
        logger.error(f"Model file not found: {e}")
        raise
    except Exception as e:
        logger.error(f"Error loading models: {e}")
        raise

# Load models on startup
load_models()

@app.route('/')
def index():
    """Home page with top 50 popular books"""
    try:
        return render_template(
            'index.html',
            book_name=list(popular_df['Book-Title'].values),
            author=list(popular_df['Book-Author'].values),
            image=list(popular_df['Image-URL-M'].values),
            votes=list(popular_df['num_ratings'].values),
            rating=list(popular_df['avg_rating'].values)
        )
    except Exception as e:
        logger.error(f"Error in index route: {e}")
        return render_template('error.html', error="Unable to load books. Please try again later."), 500

@app.route('/recommend')
def recommend_ui():
    """Recommendation page UI"""
    try:
        # Get list of all book titles for autocomplete
        book_list = list(pt.index.values)
        return render_template('recommend.html', book_list=book_list)
    except Exception as e:
        logger.error(f"Error in recommend UI route: {e}")
        return render_template('recommend.html', book_list=[])

@app.route('/recommend_books', methods=['POST'])
def recommend():
    """Generate book recommendations based on user input"""
    try:
        user_input = request.form.get('user_input', '').strip()
        
        # Input validation
        if not user_input:
            logger.warning("Empty input received")
            return render_template(
                'recommend.html',
                error="⚠️ Please enter a book name to get recommendations.",
                book_list=list(pt.index.values)
            )
        
        # Sanitize input
        user_input = user_input.strip()
        
        # Check if book exists in database
        if user_input not in pt.index:
            logger.warning(f"Book not found: {user_input}")
            return render_template(
                'recommend.html',
                error=f"❌ Book '{user_input}' not found. Please try another title.",
                book_list=list(pt.index.values)
            )
        
        # Get recommendations
        logger.info(f"Generating recommendations for: {user_input}")
        index = np.where(pt.index == user_input)[0][0]
        similar_items = sorted(
            list(enumerate(similarity_score[index])),
            key=lambda x: x[1],
            reverse=True
        )[1:app.config['MAX_RECOMMENDATIONS'] + 1]
        
        data = []
        for i in similar_items:
            item = []
            temp_df = books[books['Book-Title'] == pt.index[i[0]]]
            item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Title'].values))
            item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Author'].values))
            item.extend(list(temp_df.drop_duplicates('Book-Title')['Image-URL-M'].values))
            data.append(item)
        
        logger.info(f"Successfully generated {len(data)} recommendations")
        return render_template(
            'recommend.html',
            data=data,
            search_query=user_input,
            book_list=list(pt.index.values)
        )
        
    except Exception as e:
        logger.error(f"Error in recommend route: {e}")
        return render_template(
            'recommend.html',
            error="❌ An error occurred while generating recommendations. Please try again.",
            book_list=list(pt.index.values) if pt is not None else []
        ), 500

@app.route('/contact')
def contact():
    """Contact page"""
    try:
        return render_template('contact.html')
    except Exception as e:
        logger.error(f"Error in contact route: {e}")
        return render_template('error.html', error="Unable to load contact page."), 500

@app.route('/health')
def health():
    """Health check endpoint for deployment platforms"""
    try:
        # Check if models are loaded
        if all([popular_df is not None, pt is not None, books is not None, similarity_score is not None]):
            return jsonify({
                'status': 'healthy',
                'models_loaded': True,
                'total_books': len(pt.index) if pt is not None else 0
            }), 200
        else:
            return jsonify({
                'status': 'unhealthy',
                'models_loaded': False,
                'error': 'Models not loaded'
            }), 503
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return jsonify({
            'status': 'unhealthy',
            'error': str(e)
        }), 503

@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors"""
    return render_template('error.html', error="Page not found."), 404

@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors"""
    logger.error(f"Internal server error: {e}")
    return render_template('error.html', error="Internal server error. Please try again later."), 500

if __name__ == "__main__":
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'True') == 'True'
    
    logger.info(f"Starting Flask app on port {port}, debug={debug}")
    app.run(host='0.0.0.0', port=port, debug=debug)
