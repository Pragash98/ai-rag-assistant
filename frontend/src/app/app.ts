import { Component, ChangeDetectorRef } from '@angular/core';
import { DocumentService } from './services/document.service';
import { CommonModule } from '@angular/common';
import { ChatService } from './services/chat.service';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-root',
  templateUrl: './app.html',
  imports: [CommonModule,FormsModule],
  styleUrl: './app.css',
})
export class App {
  uploadMessage = '';
  documents: any[] = [];
  question = '';
  answer = '';
  sources: any[] = [];
  isLoading = false;
  chatHistory: any[] = [];
  selectedChat: any = null;

 

  constructor(
    private documentService: DocumentService,
    private chatService: ChatService,

    private cdr: ChangeDetectorRef,
  ) {
    this.loadDocuments();
    this.loadChatHistory();
  }

   loadDocuments() {
    this.documentService.getDocuments().subscribe({
      next: (response: any) => {
        this.documents = response.documents;
        this.cdr.markForCheck();
      },
      error: (error) => {
        console.error('Error loading documents:', error);
      },
    });
  }

  deleteDocument(documentId: string) {
    const confirmed = confirm('Are you sure you want to delete this document?');

    if (!confirmed) {
      return;
    }

    this.documentService.deleteDocument(documentId).subscribe({
      next: (response) => {
        console.log('Delete response:', response);

        this.loadDocuments();

        this.cdr.markForCheck();
      },
      error: (error) => {
        console.error('Delete error:', error);
      },
    });
  }

  viewHistoryChat(chat: any) {

  this.selectedChat = chat;

  this.question = chat.question;
  this.answer = chat.answer;
  this.sources = chat.sources;

  this.cdr.markForCheck();
}

  onFileSelected(event: Event) {
    const input = event.target as HTMLInputElement;
    const file = input.files?.[0];

    if (!file) {
      return;
    }

    this.uploadMessage = 'Uploading...';

    this.documentService.uploadDocument(file).subscribe({
      next: (response) => {
        console.log('Upload response:', response);

        this.uploadMessage = file.name + ' uploaded successfully!';

        this.cdr.markForCheck();
      },
      error: (error) => {
        console.error('Upload error:', error);

        this.uploadMessage = 'Upload failed!';

        this.cdr.markForCheck();
      },
    });
  }

  askQuestion() {
    if (!this.question.trim()) {
      return;
    }

    this.isLoading = true;
    this.answer = '';
    this.sources = [];

    this.chatService.askQuestion(this.question).subscribe({
      next: (response: any) => {
        this.answer = response.answer;
        this.sources = response.sources;
        this.isLoading = false;
        this.cdr.markForCheck();
      },
      error: (error) => {
        console.error('Chat error:', error);
        this.answer = 'Something went wrong. Please try again.';
        this.isLoading = false;
        this.cdr.markForCheck();
      },
    });
    this.loadChatHistory();
  }

  loadChatHistory() {

  this.chatService.getChatHistory().subscribe({
    next: (response: any) => {
      this.chatHistory = response.history;
      this.cdr.markForCheck();
    },
    error: (error) => {
      console.error('Error loading chat history:', error);
    }
  });
}

newChat() {

  this.question = '';
  this.answer = '';
  this.sources = [];
  this.selectedChat = null;
  this.isLoading = false;

  this.cdr.markForCheck();
}

}
