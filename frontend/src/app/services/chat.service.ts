import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class ChatService {

  private apiUrl = 'http://127.0.0.1:8001/chat';

  constructor(private http: HttpClient) {}

  askQuestion(question: string) {

    return this.http.post(`${this.apiUrl}/ask`, {
      question: question
    });
  }
  
  getChatHistory() {
    return this.http.get(`${this.apiUrl}/history`);
  }
}
