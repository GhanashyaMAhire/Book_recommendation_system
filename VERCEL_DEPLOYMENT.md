# Vercel Deployment Guide - Book Recommendation System

## ⚠️ Important Notice

**Model File Size Issue**: The ML model files total **76.61 MB**, which exceeds Vercel's **50 MB serverless function limit**. 

### You have 3 options:

---

## Option 1: Deploy to Render/Railway (RECOMMENDED ✅)

These platforms are better suited for Flask apps with ML models:

### Deploy to Render (Easiest)
```bash
# Already configured! Just:
1. Push to GitHub
2. Go to render.com
3. Create new Web Service
4. Connect your repo
5. Deploy!
```

### Deploy to Railway
```bash
# Also already configured!
1. Go to railway.app
2. New Project → Deploy from GitHub
3. Select your repo
4. Deploy!
```

**Why this is better:**
- ✅ No size limits
- ✅ Traditional server (not serverless)
- ✅ Better for ML applications
- ✅ Already configured (Procfile exists)

---

## Option 2: Vercel with External Model Storage

Host models on cloud storage and download on-demand:

### Steps:
1. Upload models to AWS S3, Google Cloud Storage, or GitHub Releases
2. Modify app to download models on first request
3. Cache in memory
4. Deploy to Vercel

**Pros:** Works on Vercel  
**Cons:** More complex, slower cold starts

---

## Option 3: Try Vercel Anyway (May Fail)

Vercel might compress the files enough, or you can try:

### Quick Deploy to Vercel

1. **Install Vercel CLI**
   ```bash
   npm install -g vercel
   ```

2. **Login**
   ```bash
   vercel login
   ```

3. **Deploy**
   ```bash
   cd "M:\Documents\Skills\CampusX - Book Recommendation System"
   vercel --prod
   ```

4. **Set Environment Variables** (in Vercel Dashboard)
   - `FLASK_ENV` = `production`
   - `FLASK_DEBUG` = `False`
   - `SECRET_KEY` = `your-random-secret-key`

### If Deployment Fails

You'll see an error like:
```
Error: Serverless Function size exceeds maximum allowed size
```

**Solution**: Use Option 1 (Render/Railway) instead.

---

## Files Created for Vercel

- ✅ `vercel.json` - Vercel configuration
- ✅ `.vercelignore` - Files to exclude from deployment

---

## My Recommendation

🎯 **Use Render or Railway** - They're already configured and work perfectly with your Flask app. Deployment takes 2 minutes and there are no size limitations.

Vercel is excellent for Next.js and serverless APIs, but traditional Flask apps with large ML models are better suited for platforms like Render or Railway.

---

## Need Help?

- **Render Guide**: See `DEPLOYMENT.md` (already created)
- **Railway Guide**: See `DEPLOYMENT.md` (already created)
- **Vercel Issues**: Let me know if you want to implement Option 2 (external model storage)

---

**Quick Command to Deploy to Render:**
1. Push to GitHub: `git add . && git commit -m "Ready for deployment" && git push`
2. Go to [render.com](https://render.com)
3. Click "New +" → "Web Service"
4. Connect your GitHub repo
5. Done! 🚀
