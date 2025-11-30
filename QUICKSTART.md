# 🚀 Quick Start Guide

Get your Travel Chatbot up and running in 5 minutes!

## Prerequisites Check

Before starting, ensure you have:
- ✅ Python 3.9 or higher installed
- ✅ Node.js 18 or higher installed
- ✅ OpenAI API key (get one at https://platform.openai.com)
- ✅ Chroma DB with indexed travel documents

## Step-by-Step Setup

### 1. Clone/Download the Project

```bash
cd chatbot-app
```

### 2. Run Setup Script

```bash
./setup.sh
```

This will:
- Create Python virtual environment
- Install all Python dependencies
- Install all Node.js dependencies
- Create `.env` configuration file

### 3. Configure Environment

Edit `backend/.env` and add your OpenAI API key:

```bash
cd backend
nano .env  # or use your favorite editor
```

Update this line:
```env
OPENAI_API_KEY=sk-your-actual-api-key-here
```

### 4. Verify Configuration (Optional but Recommended)

```bash
./check-config.sh
```

This script checks:
- .env file exists and is configured
- OpenAI API key is set
- Vector database directory exists
- All dependencies are installed

Fix any issues it reports before proceeding.

### 5. Verify Vector Database

Ensure your Chroma DB exists:

```bash
ls -la backend/data/chroma_db
```

If you don't have a vector database yet:
1. Use the indexing service from the uploaded files
2. Index your Google Drive travel documents
3. Ensure the database is at `backend/data/chroma_db`

### 5. Start the Application

#### Option A: Start Both Servers Together (Recommended)

```bash
./run.sh
```

#### Option B: Start Servers Separately

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate
python app.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm start
```

### 6. Open the Application

The frontend will automatically open at: **http://localhost:4200**

Or manually navigate to it in your browser.

## First Steps

Once the application is running:

1. **Test the connection** - You should see the welcome screen
2. **Try a simple query** - "What are my travel plans?"
3. **Check system status** - The bot will tell you if services are unavailable

### Example Queries to Try

```
"What are my Hawaii travel plans?"
"When is my next flight?"
"Show me my hotel bookings"
"What's the baggage policy for United Airlines?"
"What's the weather like in Paris in June?"
```

## Troubleshooting

### Backend won't start

**Problem:** `ModuleNotFoundError`
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

**Problem:** "Vector database not found"
- Check `backend/data/chroma_db` exists
- Verify `CHROMA_DB_PATH` in `.env`

**Problem:** "OpenAI API error"
- Verify `OPENAI_API_KEY` in `.env`
- Check your API quota at platform.openai.com

### Frontend won't start

**Problem:** `npm` errors
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

**Problem:** Port 4200 already in use
```bash
# Kill the process using port 4200
lsof -ti:4200 | xargs kill -9
```

### CORS Errors

If you see CORS errors in the browser console:
1. Ensure backend is running
2. Check backend allows `http://localhost:4200`
3. Clear browser cache and cookies

### No Results from Vector DB

**Problem:** Chat works but says "No relevant information found"
- Your vector database may be empty
- Run the indexing service to index documents
- Check database path is correct

## Verification Checklist

Before reporting issues, verify:

- [ ] Python virtual environment is activated
- [ ] All dependencies are installed (no errors in setup)
- [ ] `.env` file exists with valid `OPENAI_API_KEY`
- [ ] Backend server is running on port 5001
- [ ] Frontend server is running on port 4200
- [ ] Vector database exists and has documents
- [ ] Browser console shows no CORS errors
- [ ] You can access http://localhost:5001/health

## Getting Help

1. **Check the main README.md** for detailed documentation
2. **Review backend/README.md** for backend-specific issues
3. **Review frontend/README.md** for frontend-specific issues
4. **Check browser console** for error messages
5. **Check terminal logs** for backend errors

## Next Steps

Once everything is working:

1. **Index more documents** using the indexing service
2. **Customize the UI** in `frontend/src/app/chat/`
3. **Adjust search settings** in `backend/config/settings.py`
4. **Add authentication** (see TODO in READMEs)
5. **Deploy to production** (requires additional configuration)

## Development Mode

By default, both servers run in development mode with:
- Hot reload enabled
- Debug logging
- CORS configured for local development

For production deployment, see the main README.md.

---

**Questions?** Check the main README.md or the troubleshooting sections in backend/frontend READMEs.

**Happy chatting! 🤖✈️**