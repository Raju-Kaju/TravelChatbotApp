# Travel Chatbot Frontend

Angular application with Tailwind CSS for the Travel Chatbot interface.

## Features

- 🎨 **Modern UI**: Beautiful gradient design with Tailwind CSS
- 💬 **Real-time Chat**: Instant messaging with the AI assistant
- 📝 **Markdown Support**: Rich text formatting in responses
- 🔄 **Session Persistence**: Chat history maintained across page reloads
- 📱 **Responsive Design**: Works on desktop and mobile devices

## Prerequisites

- Node.js 18+ and npm
- Backend API running on http://localhost:5001

## Installation

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Start development server:**
   ```bash
   npm start
   ```

The application will open at `http://localhost:4200`

## Building for Production

```bash
npm run build
```

Build artifacts will be in the `dist/` directory.

## Project Structure

```
frontend/
├── src/
│   ├── app/
│   │   ├── chat/               # Chat component
│   │   │   ├── chat.component.ts
│   │   │   ├── chat.component.html
│   │   │   └── chat.component.css
│   │   ├── services/           # Angular services
│   │   │   ├── chat.service.ts
│   │   │   └── markdown.service.ts
│   │   ├── app.component.ts
│   │   └── app.module.ts
│   ├── assets/                 # Static assets
│   ├── styles.css             # Global styles with Tailwind
│   ├── index.html             # Main HTML file
│   └── main.ts                # Application bootstrap
├── tailwind.config.js         # Tailwind configuration
├── angular.json               # Angular CLI configuration
├── package.json               # Dependencies
└── tsconfig.json              # TypeScript configuration
```

## Features Explained

### Chat Service
- Manages WebSocket-like communication with backend
- Handles session management via cookies
- Maintains local message state
- Supports loading states and error handling

### Markdown Service
- Renders markdown responses from the AI
- Sanitizes HTML for security
- Supports code blocks, lists, links, and formatting

### Chat Component
- Full-screen chat interface
- Auto-scrolling to latest messages
- Keyboard shortcuts (Enter to send, Shift+Enter for newline)
- Loading indicators
- Error notifications
- Clear chat functionality

## Styling

The application uses Tailwind CSS with custom theme extensions:

- **Colors**: Custom blue/indigo gradient palette
- **Animations**: Bounce effect for loading indicators
- **Markdown**: Custom styling for rendered content
- **Responsive**: Mobile-first design approach

## API Integration

The frontend communicates with the backend at `http://localhost:5001/api/chat`:

- `POST /api/chat/message` - Send chat message
- `GET /api/chat/history` - Retrieve chat history
- `POST /api/chat/clear` - Clear chat history
- `GET /api/chat/status` - Get system status

All requests include credentials for session management.

## Development Tips

### Hot Reload
The development server supports hot module replacement. Changes to TypeScript, HTML, or CSS files will automatically reload the browser.

### Debugging
Open browser DevTools to see console logs for:
- API requests/responses
- Service initialization
- Error messages

### Customization

**Change API URL:**
Edit `src/app/services/chat.service.ts`:
```typescript
private apiUrl = 'http://your-backend-url/api/chat';
```

**Modify Theme:**
Edit `tailwind.config.js` to customize colors, fonts, spacing, etc.

**Update Welcome Message:**
Edit `src/app/chat/chat.component.html` in the welcome section.

## Troubleshooting

### CORS Errors
Ensure backend has CORS enabled for `http://localhost:4200`

### Session Not Persisting
Check that `withCredentials: true` is set in HTTP requests

### Styles Not Loading
Run `npm install` and restart dev server

### Build Errors
Clear node_modules and reinstall:
```bash
rm -rf node_modules
npm install
```

## Next Steps

- [ ] Add user authentication
- [ ] Implement file upload for documents
- [ ] Add voice input/output
- [ ] Support for multiple chat sessions
- [ ] Export chat history
- [ ] Add typing indicators
- [ ] Implement message reactions
