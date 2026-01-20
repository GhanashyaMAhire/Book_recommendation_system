# 🚀 Deployment Guide

This guide provides step-by-step instructions for deploying the Book Recommendation System to various cloud platforms.

## Table of Contents

- [Render Deployment](#render-deployment)
- [Heroku Deployment](#heroku-deployment)
- [Railway Deployment](#railway-deployment)
- [Environment Variables](#environment-variables)
- [Troubleshooting](#troubleshooting)

---

## Render Deployment

[Render](https://render.com) offers free hosting for web applications with automatic deployments from GitHub.

### Steps:

1. **Create a Render Account**
   - Go to [render.com](https://render.com) and sign up
   - Connect your GitHub account

2. **Create a New Web Service**
   - Click "New +" → "Web Service"
   - Connect your repository
   - Select the repository containing your book recommender

3. **Configure the Service**
   - **Name**: `book-recommender` (or your preferred name)
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app` (Render auto-detects from Procfile)
   - **Instance Type**: Free

4. **Set Environment Variables**
   - Click "Advanced" → "Add Environment Variable"
   - Add the following:
     ```
     FLASK_ENV=production
     FLASK_DEBUG=False
     SECRET_KEY=your-random-secret-key-here
     ```

5. **Deploy**
   - Click "Create Web Service"
   - Render will automatically build and deploy your app
   - Wait for the deployment to complete (usually 2-5 minutes)

6. **Access Your App**
   - Once deployed, you'll get a URL like: `https://book-recommender-xxxx.onrender.com`

### Auto-Deploy

Render automatically redeploys your app when you push to your main branch on GitHub.

---

## Heroku Deployment

[Heroku](https://heroku.com) is a popular platform-as-a-service (PaaS) for deploying applications.

### Prerequisites:

- Install [Heroku CLI](https://devcenter.heroku.com/articles/heroku-cli)
- Git installed on your system

### Steps:

1. **Login to Heroku**
   ```bash
   heroku login
   ```

2. **Create a New Heroku App**
   ```bash
   heroku create your-app-name
   # Or let Heroku generate a random name:
   heroku create
   ```

3. **Set Environment Variables**
   ```bash
   heroku config:set FLASK_ENV=production
   heroku config:set FLASK_DEBUG=False
   heroku config:set SECRET_KEY=$(python -c 'import secrets; print(secrets.token_hex(32))')
   ```

4. **Deploy to Heroku**
   ```bash
   git add .
   git commit -m "Prepare for Heroku deployment"
   git push heroku main
   ```

5. **Open Your App**
   ```bash
   heroku open
   ```

6. **View Logs** (if needed)
   ```bash
   heroku logs --tail
   ```

### Heroku-Specific Files

The repository already includes:
- `Procfile` - Tells Heroku how to run your app
- `runtime.txt` - Specifies Python version
- `requirements.txt` - Lists all dependencies

---

## Railway Deployment

[Railway](https://railway.app) provides simple deployment with automatic configuration detection.

### Steps:

1. **Create a Railway Account**
   - Go to [railway.app](https://railway.app)
   - Sign up with GitHub

2. **Create a New Project**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your book recommender repository

3. **Configure Environment Variables**
   - Go to your project → "Variables"
   - Add:
     ```
     FLASK_ENV=production
     FLASK_DEBUG=False
     SECRET_KEY=your-random-secret-key-here
     ```

4. **Deploy**
   - Railway automatically detects the Procfile and deploys
   - Wait for deployment to complete

5. **Generate Domain**
   - Go to "Settings" → "Generate Domain"
   - Your app will be available at: `https://your-app.up.railway.app`

---

## Environment Variables

### Required Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `FLASK_ENV` | Environment mode | `production` |
| `FLASK_DEBUG` | Debug mode (disable in production) | `False` |
| `SECRET_KEY` | Secret key for sessions | `your-random-secret-key` |

### Optional Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `PORT` | Server port | `5000` |
| `HOST` | Server host | `0.0.0.0` |

### Generating a Secret Key

```python
# Run in Python
import secrets
print(secrets.token_hex(32))
```

Or use this one-liner:
```bash
python -c 'import secrets; print(secrets.token_hex(32))'
```

---

## Troubleshooting

### Common Issues

#### 1. Application Crashes on Startup

**Problem**: App fails to start with "Application Error"

**Solutions**:
- Check logs: `heroku logs --tail` (Heroku) or view logs in dashboard (Render/Railway)
- Verify all model files exist in the `model/` directory
- Ensure `requirements.txt` includes all dependencies
- Check Python version matches `runtime.txt`

#### 2. ModuleNotFoundError

**Problem**: Missing Python packages

**Solution**:
```bash
# Regenerate requirements.txt
pip freeze > requirements.txt
git add requirements.txt
git commit -m "Update requirements"
git push
```

#### 3. Model Files Not Found

**Problem**: `FileNotFoundError: model/popular_books.pkl`

**Solutions**:
- Ensure model files are committed to Git (not in `.gitignore`)
- Verify file paths in `config.py`
- Check that model files are in the correct directory

#### 4. Large File Upload Issues

**Problem**: Git refuses to push large model files

**Solution**:
- Use Git LFS (Large File Storage)
```bash
git lfs install
git lfs track "*.pkl"
git add .gitattributes
git commit -m "Track large files with LFS"
```

#### 5. Slow Cold Starts

**Problem**: App takes long to respond after inactivity

**Explanation**: Free tiers on Render/Heroku sleep after inactivity

**Solutions**:
- Upgrade to paid tier for always-on instances
- Use uptime monitoring services (UptimeRobot) to ping your app
- Accept the cold start delay on free tier

### Health Check

Your app includes a `/health` endpoint for monitoring:

```bash
curl https://your-app-url.com/health
```

Expected response:
```json
{
  "status": "healthy",
  "models_loaded": true,
  "total_books": 8000
}
```

### Getting Help

If you encounter issues:

1. **Check Logs**: Always check application logs first
2. **Verify Environment Variables**: Ensure all required variables are set
3. **Test Locally**: Run `gunicorn app:app` locally to test production setup
4. **Review Documentation**: Check platform-specific documentation
5. **GitHub Issues**: Open an issue in the repository

---

## Performance Optimization

### For Production

1. **Enable Caching**: Consider adding Flask-Caching for model caching
2. **CDN**: Use a CDN for static assets
3. **Database**: For large-scale apps, consider moving to a database
4. **Workers**: Adjust gunicorn workers in Procfile based on your plan

### Monitoring

- **Render**: Built-in metrics dashboard
- **Heroku**: Use Heroku Metrics or add-ons like New Relic
- **Railway**: Built-in observability tools

---

## Next Steps

After successful deployment:

1. ✅ Test all features on the live site
2. ✅ Set up custom domain (optional)
3. ✅ Configure SSL/HTTPS (usually automatic)
4. ✅ Set up monitoring and alerts
5. ✅ Share your app with users!

---

**Happy Deploying! 🚀**
