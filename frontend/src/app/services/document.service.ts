import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Injectable({
  providedIn: 'root',
})
export class DocumentService {
  private apiUrl = 'http://127.0.0.1:8001/documents';

  constructor(private http: HttpClient) {}

  uploadDocument(file: File) {
    const formData = new FormData();

    formData.append('file', file);

    return this.http.post(`${this.apiUrl}/upload`, formData);
  }

  getDocuments() {
    return this.http.get(`${this.apiUrl}`);
  }

  deleteDocument(documentId: string) {
    return this.http.delete(
        `${this.apiUrl}/${documentId}`
    );
    }
}
