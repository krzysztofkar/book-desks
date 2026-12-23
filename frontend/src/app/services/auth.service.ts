import { HttpClient } from '@angular/common/http';
import { inject, Injectable } from '@angular/core';
import { tap } from 'rxjs';
import { API_URL } from '../environment';

@Injectable({ providedIn: 'root' })
export class AuthService {
  private http = inject(HttpClient);

  login(username: string, password: string) {
    return this.http
      .post<{ token: string }>(`${API_URL}/login`, { username, password })
      .pipe(tap((res) => localStorage.setItem('token', res.token)));
  }
}