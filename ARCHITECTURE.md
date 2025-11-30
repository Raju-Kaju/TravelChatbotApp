# Travel Chatbot - Technical Architecture

## System Overview

The Travel Chatbot is a full-stack application that combines vector database search with web search to provide intelligent travel assistance through a conversational interface.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         User Browser                             │
│                                                                  │
│  ┌────────────────────────────────────────────────────────┐    │
│  │            Angular Frontend (Port 4200)                 │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌─────────────┐  │    │
│  │  │ Chat         │  │ Chat         │  │ Markdown    │  │    │
│  │  │ Component    │  │ Service      │  │ Service     │  │    │
│  │  └──────────────┘  └──────────────┘  └─────────────┘  │    │
│  │                                                         │    │
│  │  Tailwind CSS | RxJS | HttpClient                      │    │
│  └────────────────────────────────────────────────────────┘    │
└───────────────────────────┬──────────────────────────────────────┘
                            │
                            │ HTTP/REST + Session Cookies
                            │
┌───────────────────────────▼──────────────────────────────────────┐
│                    Flask Backend (Port 5001)                      │
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │                   API Layer (Flask)                       │   │
│  │  ┌────────────┐  ┌────────────┐  ┌──────────────┐       │   │
│  │  │ Chat       │  │ Session    │  │ CORS         │       │   │
│  │  │ Routes     │  │ Management │  │ Handler      │       │   │
│  │  └────────────┘  └────────────┘  └──────────────┘       │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │                  Service Layer                            │   │
│  │                                                           │   │
│  │  ┌────────────────────────────────────────────────────┐  │   │
│  │  │         Chatbot Service (LangChain)                │  │   │
│  │  │  ┌──────────────┐  ┌──────────────┐              │  │   │
│  │  │  │ OpenAI       │  │ Agent        │              │  │   │
│  │  │  │ GPT-4        │  │ Executor     │              │  │   │
│  │  │  └──────────────┘  └──────────────┘              │  │   │
│  │  │                                                    │  │   │
│  │  │  ┌──────────────────────────────────────────────┐│  │   │
│  │  │  │            Tool Registry                     ││  │   │
│  │  │  │  ┌────────────────┐  ┌──────────────────┐   ││  │   │
│  │  │  │  │ Vector DB      │  │ Web Search       │   ││  │   │
│  │  │  │  │ Search Tool    │  │ Tool             │   ││  │   │
│  │  │  │  └────────────────┘  └──────────────────┘   ││  │   │
│  │  │  └──────────────────────────────────────────────┘│  │   │
│  │  └────────────────────────────────────────────────────┘  │   │
│  │                                                           │   │
│  │  ┌────────────────────┐  ┌────────────────────┐         │   │
│  │  │ Vector Store       │  │ Web Search         │         │   │
│  │  │ Service            │  │ Service            │         │   │
│  │  └────────────────────┘  └────────────────────┘         │   │
│  └──────────────────────────────────────────────────────────┘   │
└───────────────────┬───────────────────┬───────────────────────────┘
                    │                   │
                    ▼                   ▼
        ┌──────────────────┐  ┌──────────────────┐
        │   Chroma DB      │  │   DuckDuckGo     │
        │  (Vector Store)  │  │   Search API     │
        │                  │  │                  │
        │ • Embeddings     │  │ • Web Results    │
        │ • Metadata       │  │ • Snippets       │
        │ • Similarity     │  │                  │
        └──────────────────┘  └──────────────────┘
                    │
                    │
        ┌──────────────────────────────┐
        │      OpenAI API              │
        │                              │
        │  • GPT-4 (Chat)              │
        │  • text-embedding-ada-002    │
        └──────────────────────────────┘
```

## Component Breakdown

### Frontend (Angular)

#### Chat Component
- **Purpose**: Main UI for user interaction
- **Responsibilities**:
  - Display chat messages
  - Handle user input
  - Show loading states
  - Render markdown responses
- **Key Features**:
  - Auto-scrolling
  - Keyboard shortcuts
  - Error handling
  - Session persistence

#### Chat Service
- **Purpose**: API communication
- **Responsibilities**:
  - HTTP requests to backend
  - Session management via cookies
  - State management with RxJS
  - Error handling
- **Endpoints Used**:
  - POST `/api/chat/message`
  - GET `/api/chat/history`
  - POST `/api/chat/clear`

#### Markdown Service
- **Purpose**: Render formatted responses
- **Responsibilities**:
  - Parse markdown to HTML
  - Sanitize content
  - Apply custom styling

### Backend (Flask)

#### API Layer

**Chat Routes**
- Handle HTTP requests
- Session management
- Request validation
- Response formatting

**Session Management**
- Server-side sessions (Flask-Session)
- Cookie-based identification
- 24-hour expiration
- 20 message history limit

#### Service Layer

**Chatbot Service**
- **Core Component**: LangChain Agent
- **LLM**: OpenAI GPT-4
- **Tools**: Vector DB Search, Web Search
- **Memory**: Conversation buffer (10 exchanges)

**Vector Store Service**
- **Database**: Chroma DB
- **Embeddings**: OpenAI text-embedding-ada-002
- **Search Type**: Hybrid (semantic + keyword)
- **Top-K**: 5 results by default

**Web Search Service**
- **Provider**: DuckDuckGo
- **Max Results**: 3 by default
- **Fallback**: Graceful degradation if unavailable

## Data Flow

### 1. User Message Flow

```
User Input (Angular)
    ↓
Chat Service (HTTP POST)
    ↓
Flask Route (/api/chat/message)
    ↓
Session Retrieval/Creation
    ↓
Chatbot Service
    ↓
LangChain Agent
    ↓
Tool Selection & Execution
    ├─→ Vector DB Search (Chroma)
    └─→ Web Search (DuckDuckGo)
    ↓
GPT-4 Response Generation
    ↓
Response Formatting
    ↓
Session Update
    ↓
HTTP Response
    ↓
Angular UI Update
```

### 2. Vector Database Search Flow

```
Query from Agent
    ↓
Vector Store Service
    ↓
OpenAI Embedding API (query → vector)
    ↓
Chroma DB (similarity search)
    ↓
Retrieve top-k documents
    ↓
Format with metadata & links
    ↓
Return to Agent
```

### 3. Web Search Flow

```
Query from Agent
    ↓
Web Search Service
    ↓
DuckDuckGo API
    ↓
Parse results
    ↓
Format (title, snippet, URL)
    ↓
Return to Agent
```

## Session Management

### Storage
- **Type**: Server-side filesystem
- **Location**: `/tmp/flask_session`
- **Format**: Pickle files

### Session Data
```python
{
    'session_id': 'uuid-string',
    'chat_history': [
        {'role': 'user', 'content': '...'},
        {'role': 'assistant', 'content': '...'}
    ]
}
```

### Lifecycle
1. **Creation**: First request generates UUID
2. **Storage**: Cookie sent to client
3. **Retrieval**: Subsequent requests use cookie
4. **Expiration**: 24 hours or manual clear
5. **Cleanup**: Automatic by Flask-Session

## LangChain Agent Architecture

### Agent Configuration

```python
Agent = create_openai_tools_agent(
    llm=GPT-4,
    tools=[Vector_DB_Tool, Web_Search_Tool],
    prompt=System_Prompt
)

Agent_Executor = AgentExecutor(
    agent=Agent,
    tools=Tools,
    max_iterations=5
)
```

### Tool Selection Logic

The agent uses GPT-4's function calling to decide:
1. **When to use tools**: Based on user intent
2. **Which tool to use**: Vector DB first, then web
3. **How to use results**: Synthesis and citation

### Example Decision Tree

```
User: "What are my Hawaii plans?"
    ↓
Agent Analysis: Travel plans query
    ↓
Decision: Use Vector DB Search
    ↓
Tool: search_travel_database("Hawaii plans")
    ↓
Result: Found documents → Synthesize response

User: "What's the baggage policy?"
    ↓
Agent Analysis: General airline info
    ↓
Decision: Check Vector DB first
    ↓
Tool: search_travel_database("baggage policy")
    ↓
Result: Not found → Fall back to web
    ↓
Tool: search_web("United Airlines baggage policy")
    ↓
Result: Found → Synthesize response
```

## Security Considerations

### Current Implementation
- ✅ Server-side sessions (secure)
- ✅ CORS configured for specific origin
- ✅ Environment variables for secrets
- ✅ Input validation
- ✅ HTML sanitization (frontend)

### Missing (TODO)
- ⚠️ No authentication
- ⚠️ No rate limiting
- ⚠️ No request encryption (HTTPS)
- ⚠️ No API key rotation
- ⚠️ No input length limits

### Production Recommendations
1. Add user authentication (OAuth2, JWT)
2. Implement rate limiting (Redis)
3. Use HTTPS with SSL certificates
4. Add API key rotation
5. Implement WAF rules
6. Add logging and monitoring
7. Use production-grade session storage (Redis)

## Performance Characteristics

### Response Times
- **Vector DB Search**: 200-500ms
- **Web Search**: 500-1500ms
- **GPT-4 Generation**: 1000-3000ms
- **Total Response**: 2000-5000ms

### Optimization Opportunities
1. **Caching**: Cache frequent queries
2. **Streaming**: Stream GPT-4 responses
3. **Batch Processing**: Batch embeddings
4. **CDN**: Static assets via CDN
5. **Connection Pooling**: Reuse connections

### Scalability
- **Current**: Single server, single process
- **Bottleneck**: OpenAI API rate limits
- **Scaling**: Horizontal with load balancer
- **Database**: Chroma DB can cluster

## Error Handling

### Backend
```python
try:
    # Operation
except VectorDBError:
    return "Vector DB unavailable"
except WebSearchError:
    return "Web search unavailable"
except OpenAIError:
    return "AI service unavailable"
except Exception:
    return "System error"
```

### Frontend
```typescript
catchError(error => {
    this.error = "Failed to send message";
    return of(null);
})
```

### User Experience
- Graceful degradation
- Clear error messages
- Retry mechanisms
- Fallback responses

## Monitoring & Logging

### Backend Logging
- Request/response logs
- Tool execution logs
- Error stack traces
- Performance metrics

### Frontend Logging
- Console errors
- API call logs
- User actions

### Recommended Additions
- Application Performance Monitoring (APM)
- Error tracking (Sentry)
- Usage analytics
- Cost tracking (OpenAI API)

## Deployment Architecture

### Development
```
localhost:4200 (Angular)
localhost:5001 (Flask)
```

### Production (Recommended)

```
Internet
    ↓
Load Balancer (HTTPS)
    ↓
┌────────────────┬────────────────┐
│                │                │
│ Frontend       │ Frontend       │  (Static hosting)
│ (Nginx/CDN)    │ (Nginx/CDN)    │
└────────────────┴────────────────┘
    ↓
API Gateway
    ↓
┌────────────────┬────────────────┐
│                │                │
│ Backend        │ Backend        │  (Auto-scaling)
│ (Gunicorn)     │ (Gunicorn)     │
└────────────────┴────────────────┘
    ↓           ↓
┌───────────────────────────────┐
│   Shared Services             │
│   - Redis (Sessions)          │
│   - Chroma DB (Vector Store)  │
│   - PostgreSQL (Future)       │
└───────────────────────────────┘
```

## Technology Stack Summary

### Frontend
- **Framework**: Angular 17
- **Styling**: Tailwind CSS 3
- **HTTP**: Angular HttpClient
- **State**: RxJS
- **Markdown**: Marked.js

### Backend
- **Framework**: Flask 3.0
- **LLM Framework**: LangChain 0.1
- **AI Model**: OpenAI GPT-4
- **Embeddings**: OpenAI text-embedding-ada-002
- **Vector DB**: Chroma 0.4
- **Web Search**: DuckDuckGo Search 4.1
- **Sessions**: Flask-Session 0.5

### Infrastructure
- **Development**: Local filesystem
- **Production**: Docker + Kubernetes (recommended)

---

**Document Version**: 1.0  
**Last Updated**: 2024  
**Maintained By**: Development Team
