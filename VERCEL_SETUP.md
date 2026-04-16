# GitHub Push & Vercel Git Integration Setup

Your code is now Git-ready. Follow these steps to push to GitHub and redeploy via Git:

## Step 1: Create a GitHub Repository

1. Go to https://github.com/new
2. Name it: `smart-electricity-predictor`
3. **Make it Public** (so Vercel can access it)
4. Do NOT initialize with README, .gitignore, or license
5. Click **Create Repository**
6. Copy the HTTPS URL (looks like `https://github.com/yourname/smart-electricity-predictor.git`)

## Step 2: Push to GitHub

Run this in PowerShell (replace YOUR_GITHUB_URL):

```powershell
cd "c:\Users\Acer\Documents\xamp\htdocs\intellisirgardson\smart_electricity_predictor"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/smart-electricity-predictor.git
git push -u origin main
```

When prompted, use a **GitHub Personal Access Token** (not password):

1. Go to https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Name it: `vercel-deploy`
4. Check `repo` scope
5. Generate and copy the token
6. Paste it as the password

## Step 3: Connect to Vercel via Git

1. Go to https://vercel.com/dashboard
2. Click **Projects** → **Smart Electricity Predictor**
3. Go to **Settings** → **Git Integration**
4. Click **Connect Repository** (if not already connected)
5. Select your GitHub repo
6. Leave all settings as default
7. **Save**

Now every time you `git push` to GitHub, Vercel auto-deploys!

---

## Alternative: Use Vercel CLI (Already Deployed)

Your app is already live at:

- **https://smartelectricitypredictor.vercel.app**

You can update it anytime with:

```powershell
cd "c:\Users\Acer\Documents\xamp\htdocs\intellisirgardson\smart_electricity_predictor"
vercel --prod
```

No GitHub needed for this method.
