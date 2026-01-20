# 🚀 Quick Render Deployment Guide

Follow these steps to deploy your Book Recommendation System to Render:

## Step 1: Push to GitHub

```bash
# Navigate to your project directory
cd "M:\Documents\Skills\CampusX - Book Recommendation System"

# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit changes
git commit -m "Ready for Render deployment"

# Create a new repository on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/book-recommendation-system.git
git branch -M main
git push -u origin main
```

## Step 2: Deploy on Render

1. **Go to Render**: [https://render.com](https://render.com)

2. **Sign Up/Login**: Use your GitHub account

3. **Create New Web Service**:
   - Click "New +" button
   - Select "Web Service"

4. **Connect Repository**:
   - Click "Connect account" if needed
   - Find and select your `book-recommendation-system` repository
   - Click "Connect"

5. **Configure Service**:
   ```
   Name: book-recommender (or your choice)
   Environment: Python 3
   Build Command: pip install -r requirements.txt
   Start Command: gunicorn app:app
   Instance Type: Free
   ```

6. **Add Environment Variables**:
   - Click "Advanced" → "Add Environment Variable"
   - Add these:
     ```
     FLASK_ENV = production
     FLASK_DEBUG = False
     SECRET_KEY = [generate a random key - see below]
     ```

   **Generate SECRET_KEY**:
   ```bash
   python -c "import secrets; print(secrets.token_hex(32))"
   ```

7. **Deploy**:
   - Click "Create Web Service"
   - Wait 2-5 minutes for deployment
   - Your app will be live at: `https://book-recommender-xxxx.onrender.com`

## Step 3: Verify Deployment

Once deployed, test these URLs:
- `https://your-app.onrender.com/` - Home page
- `https://your-app.onrender.com/recommend` - Recommendations
- `https://your-app.onrender.com/health` - Health check

## Troubleshooting

**Build Failed?**
- Check logs in Render dashboard
- Verify `requirements.txt` is correct
- Ensure all model files are committed

**App Not Loading?**
- Check environment variables are set
- View logs for errors
- Verify `Procfile` exists

**Slow First Load?**
- Normal! Free tier "spins down" after inactivity
- First request wakes it up (takes 30-60 seconds)
- Subsequent requests are fast

## Auto-Deploy

Render automatically redeploys when you push to GitHub:
```bash
git add .
git commit -m "Update feature"
git push
```

## Need Help?

See the full deployment guide: [DEPLOYMENT.md](DEPLOYMENT.md)

---

**That's it! Your app will be live in minutes! 🎉**
