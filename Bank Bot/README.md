---
title: UNI Bank Bot
emoji: 🏦
colorFrom: blue
colorTo: indigo
sdk: streamlit
sdk_version: 1.35.0
app_file: BotUI.py
pinned: false
---

# 🏦 UNI BankBot - Digital Banking Assistant

UNI BankBot is a secure, AI-powered digital banking assistant built with Streamlit. It provides a financial dashboard, transaction tracking, loan application/management, and multi-language support (Indian languages).

## 🚀 Key Production Features

1. **Dual LLM Backend**: Runs seamlessly on local Ollama (`qwen2.5`) when running offline, or on Hugging Face Serverless Inference API (cloud `Qwen/Qwen2.5-7B-Instruct`) when deployed.
2. **Persistent Storage Support**: Automatically detects Hugging Face's persistent storage mount point (`/data`) to save SQLite data (`bankbot.db`) and custom FAQs, ensuring no user data is lost when containers restart.
3. **Enhanced Security**: Credentials are encrypted using `SHA-256` hashing rather than stored in plain text.

---

## 💻 Local Setup & Execution

### 1. Install Dependencies
Make sure you have Python 3.8+ installed. Run:
```bash
pip install -r requirements.txt
```

### 2. Start Ollama (For Local LLM Backend)
- Download and install [Ollama](https://ollama.com/).
- Run the Qwen 2.5 model locally:
  ```bash
  ollama run qwen2.5
  ```

### 3. Run the Streamlit Application
```bash
streamlit run BotUI.py
```

---

## ☁️ Hugging Face Spaces Deployment Guide

### Step 1: Create a Hugging Face Space
1. Log in to [Hugging Face](https://huggingface.co/).
2. Click on **New** -> **Space** (or go to `huggingface.co/new-space`).
3. Fill in the following details:
   - **Space Name**: E.g., `uni-bank-bot`
   - **SDK**: **Streamlit**
   - **Hardware**: **CPU Basic (Free)**
   - **Visibility**: Public or Private (according to your choice)
4. Click **Create Space**.

### Step 2: Add Hugging Face Secrets (For LLM API Access)
The serverless inference API requires a Hugging Face user access token.
1. Go to your Hugging Face Account Settings -> **Access Tokens** (`huggingface.co/settings/tokens`).
2. Click **New token**, name it (e.g. `bank-bot-token`), set the role to `read`, and click **Generate a token**. Copy the token.
3. In your newly created Hugging Face Space, navigate to the **Settings** tab.
4. Scroll down to **Variables and secrets**.
5. Click **New secret**, name it `HF_TOKEN`, paste your access token in the value field, and click **Save**.

### Step 3: Deploy the Files
You can upload the files directly using the Hugging Face Web UI, or via Git:

**Option A: Upload via Web UI (Simplest)**
1. On your Space main page, click **Files** -> **Add file** -> **Upload files**.
2. Select and upload the following files from your local workspace:
   - `BotUI.py`
   - `faqs.json`
   - `requirements.txt`
   - `.gitignore`
   - `README.md` (this file)
3. Click **Commit changes to main**.

**Option B: Upload via Git CLI**
1. Clone your Space repository:
   ```bash
   git clone https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME
   ```
2. Copy the project files (listed in Option A) into the cloned directory.
3. Commit and push the changes:
   ```bash
   git add .
   git commit -m "Deploy UNI BankBot"
   git push origin main
   ```

### Step 4: Persistent Storage (Optional but Recommended)
By default, SQLite databases reset whenever the Space restarts. To persist user registrations and logs:
1. Go to the Space **Settings** tab.
2. Scroll to the **Persistent Storage** section.
3. Choose a storage tier (e.g., small paid tier) to mount `/data`.
4. The application will automatically detect `/data` and write all user accounts, transactions, and FAQs to it.

### Step 5: Monitor Deployment
1. After uploading files, the Space will automatically build and deploy.
2. Monitor the build progress in the **Logs** tab.
3. Once built successfully, your app will be available at `https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME`

---

## 📋 Deployment Checklist

### Pre-Deployment
- [ ] All code tested locally
- [ ] Database and FAQ files backed up
- [ ] Hugging Face account created
- [ ] Access token generated
- [ ] Space created with Streamlit SDK

### File Upload
- [ ] `BotUI.py` uploaded
- [ ] `requirements.txt` uploaded
- [ ] `faqs.json` uploaded
- [ ] `dockerfile` uploaded
- [ ] `README.md` uploaded
- [ ] `.gitignore` uploaded

### Configuration
- [ ] HF_TOKEN secret added
- [ ] Persistent storage enabled (optional)
- [ ] Hardware tier selected

### Post-Deployment
- [ ] Build successful
- [ ] App accessible via URL
- [ ] User registration works
- [ ] Chat functionality works
- [ ] Theme toggle works
- [ ] All features tested

---

## 🔧 Troubleshooting

### Build Fails
- Check **Logs** tab for error messages
- Verify all dependencies in `requirements.txt`
- Ensure Python version compatibility (3.9+)

### Database Issues
- Enable persistent storage in Space settings
- Check that `/data` directory is accessible
- Verify database permissions

### LLM Not Responding
- Verify HF_TOKEN is correctly set
- Check Hugging Face API status
- Ensure model is available on Hugging Face Hub

---

## 📊 Resource Requirements

### Minimum (Free Tier)
- CPU: 2 vCPU
- RAM: 16 GB
- Storage: 50 GB (with persistent storage)

### Recommended (Paid Tier)
- CPU: 4 vCPU
- RAM: 32 GB
- Storage: 100 GB (with persistent storage)

---

## 🔒 Security Considerations

1. **API Keys**: Never commit HF_TOKEN to public repositories
2. **User Data**: All passwords are hashed using bcrypt/SHA-256
3. **HTTPS**: Hugging Face Spaces automatically provides HTTPS
4. **Rate Limiting**: Consider implementing rate limiting for production use
