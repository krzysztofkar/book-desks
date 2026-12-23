import { HttpClient } from '@angular/common/http';
import { inject, Injectable, signal } from '@angular/core';
import { API_URL } from '../environment';
import { Employee } from '../models';

@Injectable({ providedIn: 'root' })
export class DeskService {
  private http = inject(HttpClient);

  employees = signal<Employee[]>([]);

  loadEmployees(): void {
    this.http
      .get<Employee[]>(`${API_URL}/employees`)
      .subscribe((list) => this.employees.set(list));
  }
}
