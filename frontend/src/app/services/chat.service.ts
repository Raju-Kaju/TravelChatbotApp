import { Injectable } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';
import { Observable, BehaviorSubject } from 'rxjs';
import { tap, catchError } from 'rxjs/operators';

export interface ChatMessage {
  role: 'user' | 'assistant';
  content: string;
  timestamp?: Date;
}

export interface ChatResponse {
  response: string;
  session_id: string;
  success: boolean;
  error?: string;
}

export interface ChatHistory {
  history: ChatMessage[];
  session_id: string;
  message_count: number;
}

@Injectable({
  providedIn: 'root'
})
export class ChatService {
  private apiUrl = 'http://localhost:5001/api/chat';
  private messagesSubject = new BehaviorSubject<ChatMessage[]>([]);
  public messages$ = this.messagesSubject.asObservable();
  
  private loadingSubject = new BehaviorSubject<boolean>(false);
  public loading$ = this.loadingSubject.asObservable();

  constructor(private http: HttpClient) {
    this.loadHistory();
  }

  private getHeaders(): HttpHeaders {
    return new HttpHeaders({
      'Content-Type': 'application/json'
    });
  }

  sendMessage(message: string): Observable<ChatResponse> {
    this.loadingSubject.next(true);
    
    // Add user message immediately
    const userMessage: ChatMessage = {
      role: 'user',
      content: message,
      timestamp: new Date()
    };
    
    const currentMessages = this.messagesSubject.value;
    this.messagesSubject.next([...currentMessages, userMessage]);

    return this.http.post<ChatResponse>(
      `${this.apiUrl}/message`,
      { message },
      { 
        headers: this.getHeaders(),
        withCredentials: true 
      }
    ).pipe(
      tap(response => {
        // Add assistant response
        const assistantMessage: ChatMessage = {
          role: 'assistant',
          content: response.response,
          timestamp: new Date()
        };
        
        const messages = this.messagesSubject.value;
        this.messagesSubject.next([...messages, assistantMessage]);
        
        this.loadingSubject.next(false);
      }),
      catchError(error => {
        console.error('Chat service error:', error);
        console.error('Error status:', error.status);
        console.error('Error details:', error.error);
        this.loadingSubject.next(false);
        throw error;
      })
    );
  }

  loadHistory(): void {
    this.http.get<ChatHistory>(
      `${this.apiUrl}/history`,
      { 
        headers: this.getHeaders(),
        withCredentials: true 
      }
    ).subscribe({
      next: (data) => {
        const messages = data.history.map(msg => ({
          ...msg,
          timestamp: new Date()
        }));
        this.messagesSubject.next(messages);
      },
      error: (error) => {
        console.error('Failed to load chat history:', error);
      }
    });
  }

  clearHistory(): Observable<any> {
    return this.http.post(
      `${this.apiUrl}/clear`,
      {},
      { 
        headers: this.getHeaders(),
        withCredentials: true 
      }
    ).pipe(
      tap(() => {
        this.messagesSubject.next([]);
      })
    );
  }

  getStatus(): Observable<any> {
    return this.http.get(
      `${this.apiUrl}/status`,
      { 
        headers: this.getHeaders(),
        withCredentials: true 
      }
    );
  }
}