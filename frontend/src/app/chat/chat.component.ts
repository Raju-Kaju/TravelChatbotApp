import { Component, OnInit, ViewChild, ElementRef, AfterViewChecked } from '@angular/core';
import { ChatService, ChatMessage } from '../services/chat.service';
import { MarkdownService } from '../services/markdown.service';

@Component({
  selector: 'app-chat',
  templateUrl: './chat.component.html',
  styleUrls: ['./chat.component.css']
})
export class ChatComponent implements OnInit, AfterViewChecked {
  @ViewChild('messagesContainer') private messagesContainer!: ElementRef;
  
  messages: ChatMessage[] = [];
  newMessage: string = '';
  loading: boolean = false;
  error: string = '';
  
  private shouldScroll = false;

  constructor(
    public chatService: ChatService,
    public markdownService: MarkdownService
  ) {}

  ngOnInit(): void {
    // Subscribe to messages
    this.chatService.messages$.subscribe(messages => {
      this.messages = messages;
      this.shouldScroll = true;
    });

    // Subscribe to loading state
    this.chatService.loading$.subscribe(loading => {
      this.loading = loading;
    });
  }

  ngAfterViewChecked(): void {
    if (this.shouldScroll) {
      this.scrollToBottom();
      this.shouldScroll = false;
    }
  }

  sendMessage(): void {
    if (!this.newMessage.trim() || this.loading) {
      return;
    }

    const message = this.newMessage.trim();
    this.newMessage = '';
    this.error = '';

    this.chatService.sendMessage(message).subscribe({
      error: (error) => {
        console.error('Error sending message:', error);
        
        // Show more detailed error
        if (error.error && error.error.details) {
          this.error = `Error: ${error.error.details}`;
        } else if (error.status === 0) {
          this.error = 'Cannot connect to server. Is the backend running?';
        } else if (error.status === 500) {
          this.error = 'Server error. Check backend logs for details.';
        } else {
          this.error = `Failed to send message (${error.status}). Please try again.`;
        }
        
        this.loading = false;
      }
    });
  }

  clearChat(): void {
    if (confirm('Are you sure you want to clear the chat history?')) {
      this.chatService.clearHistory().subscribe({
        next: () => {
          this.error = '';
        },
        error: (error) => {
          console.error('Error clearing chat:', error);
          this.error = 'Failed to clear chat history.';
        }
      });
    }
  }

  onKeyPress(event: KeyboardEvent): void {
    if (event.key === 'Enter' && !event.shiftKey) {
      event.preventDefault();
      this.sendMessage();
    }
  }

  private scrollToBottom(): void {
    try {
      if (this.messagesContainer) {
        const element = this.messagesContainer.nativeElement;
        element.scrollTop = element.scrollHeight;
      }
    } catch (err) {
      console.error('Scroll error:', err);
    }
  }

  getMessageHtml(content: string): any {
    return this.markdownService.renderMarkdown(content);
  }
}