# 🤖 Travel Chatbot - AI-Powered Travel Assistant

A full-stack conversational AI chatbot that helps users manage their travel plans by searching through indexed documents in a vector database and augmenting with web search when needed.

## 🌟 Features

- **🔍 Vector Database Search**: Semantic search over your travel documents stored in Chroma DB
- **🌐 Web Search Integration**: DuckDuckGo search for external information (airline policies, weather, etc.)
- **🧠 LangChain Agent**: Intelligent tool selection and response generation using GPT-4
- **💬 Conversation Memory**: Session-based chat history (last 10 exchanges)
- **📝 Markdown Responses**: Rich formatting with citations and links
- **🎨 Modern UI**: Beautiful Angular frontend with Tailwind CSS
- **🔗 Google Drive Links**: Direct links to source documents when available

## 🏗️ Architecture

```
┌─────────────────┐
│  Angular UI     │
│  (Port 4200)    │
└────────┬────────┘
         │
         │ HTTP/REST
         ▼
┌─────────────────┐
│  Flask API      │
│  (Port 5001)    │
└────────┬────────┘
         │
         ├──────────────┬──────────────┐
         ▼              ▼              ▼
┌──────────────┐ ┌──────────┐ ┌──────────────┐
│ LangChain    │ │ Chroma   │ │ DuckDuckGo   │
│ Agent + GPT-4│ │ Vector DB│ │ Search       │
└──────────────┘ └──────────┘ └──────────────┘
```

## 📋 Prerequisites

### Backend
- Python 3.9+
- OpenAI API key
- Chroma DB with indexed travel documents

### Frontend
- Node.js 18+
- npm or yarn

## 🚀 Quick Start

### 1. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY

# Ensure vector database exists
# Make sure ./data/chroma_db directory contains your indexed documents

# Start server
python app.py
```

Backend will run on `http://localhost:5001`

### 2. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

Frontend will open at `http://localhost:4200`

## 📁 Project Structure

```
chatbot-app/
├── backend/
│   ├── app.py                      # Flask application
│   ├── config/
│   │   └── settings.py            # Configuration
│   ├── services/
│   │   ├── vector_store_service.py # Chroma DB integration
│   │   ├── web_search_service.py   # DuckDuckGo search
│   │   └── chatbot_service.py      # LangChain agent
│   ├── routes/
│   │   └── chat_routes.py         # API endpoints
│   ├── requirements.txt           # Python dependencies
│   └── README.md
│
└── frontend/
    ├── src/
    │   ├── app/
    │   │   ├── chat/              # Chat component
    │   │   └── services/          # Angular services
    │   └── styles.css             # Tailwind styles
    ├── package.json               # Node dependencies
    └── README.md
```

## 🔧 Configuration

### Backend (.env)

```env
# Required
OPENAI_API_KEY=sk-...

# Vector Database
CHROMA_DB_PATH=./data/chroma_db
EMBEDDING_MODEL=text-embedding-ada-002

# Search Settings
SEARCH_TYPE=hybrid
TOP_K_RESULTS=5

# Optional
OPENAI_MODEL=gpt-4
OPENAI_TEMPERATURE=0.7
```

### Frontend

No configuration needed. API URL is set to `http://localhost:5001`

## 💡 Usage Examples

### Example 1: Finding Travel Plans
```
User: "What are my Hawaii travel plans?"
Bot: "I found your Hawaii trip! You're traveling from May 15-22, 2024..."
     [Shows details with citations and Google Drive links]
```

### Example 2: Web Search Integration
```
User: "What's the luggage limit for my United flight?"
Bot: [Searches vector DB first]
     [Falls back to web search if not found]
     "For United Airlines flights, you can bring..."
```

### Example 3: Multi-turn Conversation
```
User: "When is my New York trip?"
Bot: "Your New York trip is scheduled for June 10-15, 2024."
User: "What hotel am I staying at?"
Bot: "Based on your itinerary, you're staying at the Marriott Times Square."
```

## 🛠️ API Endpoints

### Chat Endpoints

- `POST /api/chat/message` - Send a message
  ```json
  {
    "message": "What are my travel plans?"
  }
  ```

- `GET /api/chat/history` - Get chat history
- `POST /api/chat/clear` - Clear chat history
- `GET /api/chat/status` - Get system status

### Health Check

- `GET /health` - Server health check

## 🔍 How It Works

1. **User sends message** via Angular UI
2. **Flask receives request** and creates/retrieves session
3. **LangChain Agent analyzes** the message
4. **Agent selects tools**:
   - Searches vector DB for travel documents
   - Falls back to web search if needed
5. **GPT-4 generates response** with context from tools
6. **Response formatted** with Markdown and citations
7. **UI displays** rich formatted response

## 🎯 Key Technologies

### Backend
- **Flask**: Web framework
- **LangChain**: Agent orchestration
- **OpenAI GPT-4**: Language model
- **Chroma DB**: Vector database
- **DuckDuckGo**: Web search
- **Flask-Session**: Session management

### Frontend
- **Angular 17**: Frontend framework
- **Tailwind CSS**: Styling
- **RxJS**: Reactive programming
- **Marked**: Markdown parsing

## 🔐 Security Notes

- Sessions are server-side (stored in `/tmp/flask_session`)
- CORS is configured for `localhost:4200`
- No authentication currently (add before production)
- API keys stored in environment variables

## 📊 Performance

- **Response time**: 2-5 seconds (depending on tool usage)
- **Session limit**: 20 messages (10 exchanges)
- **Context window**: Last 10 messages sent to GPT-4
- **Vector search**: Top 5 results by default

## 🐛 Troubleshooting

### Backend Issues

**Vector database not found:**
```bash
# Check path in .env
CHROMA_DB_PATH=./data/chroma_db

# Ensure directory exists and has documents
ls -la ./data/chroma_db
```

**OpenAI API errors:**
```bash
# Verify API key
echo $OPENAI_API_KEY

# Check quota at platform.openai.com
```

**DuckDuckGo search fails:**
- Service may be temporarily unavailable
- Check internet connection
- Bot will inform user gracefully

### Frontend Issues

**CORS errors:**
- Ensure backend CORS includes `http://localhost:4200`
- Check browser console for specific error

**Session not persisting:**
- Clear browser cookies
- Restart both servers

**UI not updating:**
- Check browser console for errors
- Verify API responses in Network tab

## 🚧 Future Enhancements

### Planned Features
- [ ] PostgreSQL for session storage
- [ ] User authentication and authorization
- [ ] Multiple concurrent chat sessions
- [ ] File upload for on-the-fly indexing
- [ ] Voice input/output
- [ ] Export chat history
- [ ] Admin dashboard
- [ ] Usage analytics
- [ ] Rate limiting
- [ ] Caching layer

### Potential Improvements
- Streaming responses for faster perception
- Support for other vector databases
- Multiple LLM providers (Anthropic, Llama, etc.)
- Advanced search filters
- Document preview in chat
- Mobile app (React Native)

## 📝 Development

### Running Tests

Backend:
```bash
cd backend
pytest
```

Frontend:
```bash
cd frontend
ng test
```

### Code Style

Backend: Follow PEP 8
Frontend: Follow Angular style guide

## 📄 License

This project is for educational/demonstration purposes.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📧 Support

For issues or questions:
- Check the troubleshooting section
- Review backend/frontend READMEs
- Open an issue on GitHub

## 🙏 Acknowledgments

- OpenAI for GPT-4 and embeddings
- LangChain for agent framework
- Chroma for vector database
- Angular and Tailwind teams

---

**Happy Traveling! ✈️🌍**
