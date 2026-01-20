# 📚 Book Recommendation System

A machine learning-powered book recommendation system built with Flask that helps users discover their next great read. The system features a curated list of top 50 books and provides personalized recommendations based on collaborative filtering.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

- **Top 50 Books**: Browse a curated collection of the most popular books based on ratings and reviews
- **Smart Recommendations**: Get 5 personalized book recommendations based on your favorite books
- **Autocomplete Search**: Intelligent search with autocomplete suggestions for easy book discovery
- **Responsive Design**: Beautiful, mobile-friendly interface that works on all devices
- **Real-time Feedback**: Loading states and error messages for better user experience
- **Production Ready**: Configured for deployment on Heroku, Render, Railway, and other platforms

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or higher
- pip (Python package manager)

### Local Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/book-recommendation-system.git
   cd book-recommendation-system
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables** (optional)
   ```bash
   # Copy the example env file
   cp .env.example .env
   
   # Edit .env with your preferred settings
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open your browser**
   ```
   Navigate to: http://localhost:5000
   ```

## 📁 Project Structure

```
book-recommendation-system/
├── app.py                  # Main Flask application
├── config.py              # Configuration management
├── requirements.txt       # Python dependencies
├── Procfile              # Deployment configuration
├── runtime.txt           # Python version specification
├── .env.example          # Environment variables template
├── .gitignore           # Git ignore rules
├── model/               # ML models and data
│   ├── popular_books.pkl
│   ├── pt.pkl
│   ├── books.pkl
│   └── similarity_score.pkl
├── templates/           # HTML templates
│   ├── index.html
│   ├── recommend.html
│   ├── contact.html
│   └── error.html
├── data/               # Raw datasets
│   ├── Books.csv
│   ├── Ratings.csv
│   └── Users.csv
└── notebooks/          # Jupyter notebooks
    └── book-recommender-system.ipynb
```

## 🛠️ Technology Stack

- **Backend**: Flask 3.0
- **ML Libraries**: NumPy, Pandas, Scikit-learn
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **Server**: Gunicorn (production)
- **Deployment**: Heroku, Render, Railway compatible

## 🎯 How It Works

1. **Data Processing**: The system uses collaborative filtering based on user ratings
2. **Similarity Calculation**: Cosine similarity is computed between books based on user preferences
3. **Recommendations**: When you search for a book, the system finds the 5 most similar books
4. **Popular Books**: Top 50 books are ranked by average rating and number of votes

## 🌐 Deployment

> [!WARNING]
> **Vercel Limitation**: The ML model files (76.61 MB) exceed Vercel's 50 MB serverless function limit. **Render or Railway are recommended** for this application.

### Deploy to Render (Recommended ✅)

1. Create a new Web Service on [Render](https://render.com)
2. Connect your GitHub repository
3. Render will automatically detect the `Procfile`
4. Set environment variables:
   - `FLASK_ENV=production`
   - `SECRET_KEY=your-secret-key`
5. Deploy!

### Deploy to Railway

1. Create a new project on [Railway](https://railway.app)
2. Connect your GitHub repository
3. Railway will auto-detect the configuration
4. Add environment variables in the Railway dashboard
5. Deploy!

### Deploy to Vercel (Not Recommended for This App)

Due to model file size limitations, Vercel deployment may fail. If you still want to try:

```bash
npm install -g vercel
vercel login
vercel --prod
```

See [VERCEL_DEPLOYMENT.md](VERCEL_DEPLOYMENT.md) for details and alternatives.

For detailed deployment instructions, see [DEPLOYMENT.md](DEPLOYMENT.md)

## 📊 API Endpoints

- `GET /` - Home page with top 50 books
- `GET /recommend` - Recommendation search page
- `POST /recommend_books` - Get book recommendations
- `GET /contact` - Contact information
- `GET /health` - Health check endpoint for monitoring

## 🔧 Configuration

The application uses environment variables for configuration:

```bash
FLASK_ENV=development          # development or production
FLASK_DEBUG=True              # Enable/disable debug mode
SECRET_KEY=your-secret-key    # Secret key for sessions
HOST=0.0.0.0                 # Server host
PORT=5000                    # Server port
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your Profile](https://linkedin.com/in/yourprofile)
- Email: bookrecommender@example.com

## 🙏 Acknowledgments

- Dataset: Book-Crossing Dataset
- Inspiration: CampusX Machine Learning Course
- UI Design: Modern glassmorphism design principles

## 📸 Screenshots

### Home Page - Top 50 Books
![Home Page](screenshots/home.png)

### Recommendation Page
![Recommendations](screenshots/recommend.png)

---

**Made with ❤️ and Python**
