# Travel Chatbot Backend

A Flask-based backend API for the Travel Chatbot with vector database search and web search capabilities.

## Features

- 🤖 **LangChain Agent**: Intelligent conversation handling with tool usage
- 🔍 **Vector Database Search**: Semantic search over travel documents using Chroma DB
- 🌐 **Web Search**: DuckDuckGo integration for external information
- 💬 **Session Management**: Flask server-side sessions for conversation memory
- 📝 **Hybrid Search**: Combines semantic and keyword search for better results

## Prerequisites

- Python 3.9+
- OpenAI API key
- Chroma DB with indexed travel documents

## Installation

1. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment:**
   ```bash
   cp .env.example .env
   # Edit .env and add your OPENAI_API_KEY
   ```

4. **Ensure Chroma DB exists:**
   Make sure your vector database is available at the path specified in `CHROMA_DB_PATH` (default: `./data/chroma_db`)

## Configuration

Edit `.env` file with your settings:

```env
# Required
OPENAI_API_KEY=sk-...

# Vector Database
CHROMA_DB_PATH=./data/chroma_db

# Optional (has defaults)
OPENAI_MODEL=gpt-4
SEARCH_TYPE=hybrid
TOP_K_RESULTS=5
```

## Running the Server

```bash
python app.py
```

The server will start on `http://localhost:5001`

## API Endpoints

### Health Check
```
GET /health
```

### Send Message
```
POST /api/chat/message
Content-Type: application/json

{
  "message": "What are my Hawaii travel plans?"
}
```

### Get Chat History
```
GET /api/chat/history
```

### Clear Chat History
```
POST /api/chat/clear
```

### Get System Status
```
GET /api/chat/status
```

## Project Structure

```
backend/
├── app.py                      # Main Flask application
├── config/
│   └── settings.py            # Configuration settings
├── services/
│   ├── vector_store_service.py # Chroma DB integration
│   ├── web_search_service.py   # DuckDuckGo search
│   └── chatbot_service.py      # LangChain agent
├── routes/
│   └── chat_routes.py         # API endpoints
└── requirements.txt           # Python dependencies
```

## How It Works

1. **User sends a message** via POST to `/api/chat/message`
2. **Session is created/retrieved** with conversation history
3. **LangChain agent** decides which tools to use:
   - **Vector DB Search**: For user's travel documents
   - **Web Search**: For external information (policies, weather, etc.)
4. **Agent generates response** using GPT-4
5. **Response is returned** with citations and formatting
6. **History is stored** in Flask session

## Tool Usage

The chatbot has two tools:

### 1. Vector Database Search
- Searches user's indexed travel documents
- Returns relevant passages with citations
- Includes Google Drive links when available

### 2. Web Search
- Searches DuckDuckGo for current information
- Used for airline policies, weather, destinations
- Returns top 3 results with snippets

## Error Handling

The chatbot gracefully handles:
- Vector database unavailable
- Web search failures
- OpenAI API errors
- Empty/invalid queries

## Session Management

- Sessions are stored server-side in `/tmp/flask_session`
- Each session maintains last 20 messages (10 exchanges)
- Sessions expire after 24 hours
- Session ID is automatically created on first request

## Development

### Enable Debug Mode
Debug mode is enabled by default. To disable:
```python
# In app.py
app.run(debug=False, port=5001)
```

### View Logs
All operations are logged. Check console output for detailed information.

## Troubleshooting

### "Vector database search service is currently unavailable"
- Ensure Chroma DB path is correct in `.env`
- Verify database has indexed documents
- Check permissions on database directory

### "Web search service is currently unavailable"
- DuckDuckGo may be temporarily blocked
- Check internet connection
- Try again after a few moments

### "OpenAI API error"
- Verify `OPENAI_API_KEY` is set correctly
- Check API quota/billing
- Ensure model name is correct

## Next Steps

- [ ] Replace Flask sessions with PostgreSQL
- [ ] Add authentication
- [ ] Implement rate limiting
- [ ] Add conversation export
- [ ] Support multi-user sessions
