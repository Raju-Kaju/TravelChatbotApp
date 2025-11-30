# 🎯 Getting Started with Travel Chatbot

Welcome! This guide will help you get the Travel Chatbot running on your machine in about 10 minutes.

## 📋 What You Need

Before starting, make sure you have:

### Required Software
- [ ] **Python 3.9 or higher** - [Download](https://www.python.org/downloads/)
- [ ] **Node.js 18 or higher** - [Download](https://nodejs.org/)
- [ ] **Git** (optional, for version control) - [Download](https://git-scm.com/)

### Required Accounts/Keys
- [ ] **OpenAI API Key** - [Get one here](https://platform.openai.com/api-keys)
  - You'll need billing set up
  - Recommended: Add $10-20 credit to start

### Required Data
- [ ] **Chroma Vector Database** with indexed travel documents
  - Should be located at `backend/data/chroma_db`
  - If you don't have this, you'll need to index documents first

## 🔍 Verify Prerequisites

### Check Python
```bash
python3 --version
# Should show: Python 3.9.x or higher
```

### Check Node.js
```bash
node --version
# Should show: v18.x.x or higher

npm --version
# Should show: 9.x.x or higher
```

### Check OpenAI API Key
```bash
# Test your API key (replace with your actual key)
curl https://api.openai.com/v1/models \
  -H "Authorization: Bearer sk-your-key-here"

# Should return a list of available models
```

## 🚀 Installation Steps

### Step 1: Extract the Project

```bash
# If you received a ZIP file
unzip chatbot-app.zip
cd chatbot-app

# Or if cloned from Git
git clone <repository-url>
cd chatbot-app
```

### Step 2: Run Automated Setup

The easiest way is to use the setup script:

```bash
chmod +x setup.sh
./setup.sh
```

This will:
1. Create Python virtual environment
2. Install Python dependencies
3. Install Node.js dependencies
4. Create `.env` file from template

**Wait for it to complete** (may take 2-5 minutes)

### Step 3: Configure Environment

The application uses a `.env` file to load configuration. Create it from the example:

```bash
cd backend
cp .env.example .env
nano .env  # or use your favorite editor (vim, code, etc.)
```

**Required changes:**
```env
# Change this line:
OPENAI_API_KEY=sk-your-actual-api-key-here

# To your actual key:
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx
```

**How it works:**
- The app uses `python-dotenv` to load variables from `.env`
- This happens automatically when you start the backend
- Never commit `.env` to git (it's in `.gitignore`)

**Optional changes** (defaults are fine for testing):
```env
# Change this line:
OPENAI_API_KEY=your_openai_api_key_here

# To your actual key:
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx
```

**Optional changes** (defaults are fine for testing):
```env
OPENAI_MODEL=gpt-4                    # Can use gpt-3.5-turbo to save costs
CHROMA_DB_PATH=./data/chroma_db      # Update if your DB is elsewhere
SEARCH_TYPE=hybrid                    # semantic, keyword, or hybrid
```

Save and exit (Ctrl+X, then Y, then Enter in nano)

### Step 4: Verify Vector Database

Make sure your Chroma DB exists:

```bash
# Still in backend/ directory
ls -la data/chroma_db

# Should show chroma.sqlite3 and other files
```

**If you don't see the database:**
1. You need to index documents first using the indexing service
2. Or copy your existing Chroma DB to `backend/data/chroma_db`
3. Or update `CHROMA_DB_PATH` in `.env` to point to your DB

### Step 5: Start the Application

#### Option A: Both Servers Together (Easiest)

```bash
cd ..  # Go back to project root
./run.sh
```

This starts both backend and frontend.

#### Option B: Servers Separately (Two Terminals)

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
python app.py
```

You should see:
```
🤖 Travel Chatbot API Server
====================================
Environment: Development
API URL: http://localhost:5001
...
🚀 Server starting...
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm start
```

You should see:
```
** Angular Live Development Server is listening on localhost:4200 **
```

### Step 6: Open the Application

The application will automatically open in your browser, or manually go to:

**http://localhost:4200**

You should see the Travel Assistant welcome screen!

## ✅ Verification Steps

### 1. Check Backend Health

Open a new terminal:
```bash
curl http://localhost:5001/health
```

Should return:
```json
{
  "status": "healthy",
  "service": "Travel Chatbot API"
}
```

### 2. Test a Simple Query

In the chat interface, try:
```
What are my travel plans?
```

Or:
```
Hello, are you working?
```

### 3. Check Browser Console

Press F12 in your browser and check the Console tab.
- No red errors = Good! ✅
- CORS errors = Backend not running or misconfigured ❌

### 4. Check System Status

In the chat, type:
```
Can you check your system status?
```

The bot should report status of:
- Vector database
- Web search
- LLM (GPT-4)

## 🎮 Try These Example Queries

Once running, try:

### Travel Plans
```
"What are my Hawaii travel plans?"
"When is my next flight?"
"Show me my hotel bookings"
"What's my travel itinerary for next month?"
```

### Flight Information
```
"What time is my flight to New York?"
"What's my confirmation number for the United flight?"
"Am I flying business or economy class?"
```

### General Travel Info
```
"What's the baggage policy for United Airlines?"
"What's the weather like in Paris?"
"What are popular attractions in Tokyo?"
"Tell me about travel insurance options"
```

## 🐛 Common Issues & Solutions

### Issue 1: "ModuleNotFoundError" (Backend)

**Problem:** Missing Python packages

**Solution:**
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

### Issue 2: "npm install" Fails (Frontend)

**Problem:** Node version mismatch or corrupted cache

**Solution:**
```bash
cd frontend
rm -rf node_modules package-lock.json
npm cache clean --force
npm install
```

### Issue 3: "Vector database not found"

**Problem:** Chroma DB path is incorrect

**Solution:**
```bash
# Check current path in .env
cat backend/.env | grep CHROMA_DB_PATH

# Update to correct path
nano backend/.env  # Edit CHROMA_DB_PATH

# Verify DB exists
ls -la <your-db-path>
```

### Issue 4: "OpenAI API Error"

**Problem:** Invalid or expired API key

**Solution:**
1. Go to https://platform.openai.com/api-keys
2. Verify your key is active
3. Check billing is set up
4. Generate new key if needed
5. Update in `backend/.env`

### Issue 5: Frontend Shows Blank Page

**Problem:** Build or routing issue

**Solution:**
```bash
cd frontend
rm -rf dist/ .angular/
npm start
```

### Issue 6: Port Already in Use

**Problem:** Another service using port 5001 or 4200

**Solution:**

For port 5001 (Backend):
```bash
# Find and kill process
lsof -ti:5001 | xargs kill -9

# Or use different port in backend/app.py
# Change: app.run(debug=True, port=5001)
# To:     app.run(debug=True, port=5002)
```

For port 4200 (Frontend):
```bash
# Kill process
lsof -ti:4200 | xargs kill -9

# Or use different port
ng serve --port 4201
```

### Issue 7: CORS Errors in Browser

**Problem:** Backend not allowing frontend origin

**Solution:**
1. Ensure backend is running
2. Check `backend/app.py` has:
   ```python
   CORS(app, origins=['http://localhost:4200'])
   ```
3. Clear browser cache and cookies
4. Restart both servers

### Issue 8: "No Relevant Information Found"

**Problem:** Vector database is empty or query not matching

**Solution:**
1. Verify DB has documents:
   ```bash
   # Check collection count in Python
   python3
   >>> import chromadb
   >>> client = chromadb.PersistentClient(path="backend/data/chroma_db")
   >>> collection = client.get_collection("documents")
   >>> print(collection.count())
   ```
2. If count is 0, you need to index documents
3. Try broader queries like "travel" or "plans"

## 📊 System Requirements

### Minimum
- **CPU**: 2 cores
- **RAM**: 4 GB
- **Disk**: 5 GB free space
- **Internet**: Required for OpenAI API and DuckDuckGo

### Recommended
- **CPU**: 4 cores
- **RAM**: 8 GB
- **Disk**: 10 GB free space (SSD preferred)
- **Internet**: Broadband connection

## 💡 Pro Tips

### Tip 1: Save API Costs

Use GPT-3.5-Turbo instead of GPT-4 for testing:
```env
# In backend/.env
OPENAI_MODEL=gpt-3.5-turbo  # ~10x cheaper
```

### Tip 2: Faster Development

Enable hot reload is already on by default, but you can also:
```bash
# Backend with auto-reload
export FLASK_DEBUG=1
python app.py

# Frontend is already in watch mode
npm start
```

### Tip 3: View Logs

**Backend logs:**
- Terminal output shows all activity
- Add more logging in code if needed

**Frontend logs:**
- Browser console (F12)
- Network tab for API calls

### Tip 4: Clear Everything and Start Fresh

```bash
# Backend
cd backend
rm -rf venv/
rm -rf __pycache__/
rm -rf /tmp/flask_session/

# Frontend
cd frontend
rm -rf node_modules/
rm -rf dist/
rm -rf .angular/

# Then re-run setup.sh
```

## 🔄 Stopping the Application

### If using run.sh:
Press **Ctrl+C** in the terminal

### If running separately:
Press **Ctrl+C** in each terminal window

### Force stop if needed:
```bash
# Kill backend
lsof -ti:5001 | xargs kill -9

# Kill frontend
lsof -ti:4200 | xargs kill -9
```

## 📚 Next Steps

Once you have it running:

1. **Read the Documentation**
   - `README.md` - Full project overview
   - `ARCHITECTURE.md` - How it works
   - `DEPLOYMENT.md` - Production deployment

2. **Customize the Application**
   - Change UI colors in `frontend/tailwind.config.js`
   - Modify prompts in `backend/services/chatbot_service.py`
   - Adjust search settings in `backend/config/settings.py`

3. **Add Your Data**
   - Index your travel documents
   - Update vector database
   - Test with your specific queries

4. **Deploy to Production**
   - Follow `DEPLOYMENT.md`
   - Set up proper authentication
   - Configure monitoring

## 🆘 Still Having Issues?

If you're still stuck:

1. **Check all prerequisites** are met
2. **Review error messages** carefully
3. **Search this guide** for the error
4. **Check individual READMEs** in backend/ and frontend/
5. **Verify all files** were extracted properly
6. **Try on a fresh environment** (new VM or container)

## 📞 Getting Help

1. Check troubleshooting sections
2. Review the documentation
3. Look at browser console errors
4. Check backend terminal output
5. Contact support with:
   - Error messages
   - Steps to reproduce
   - System information
   - Screenshots if relevant

---

**🎉 Congratulations!**

You should now have a fully functional Travel Chatbot running locally!

Happy chatting! 🤖✈️

---

**Last Updated**: 2024  
**Version**: 1.0  
**Support**: See documentation or contact development team