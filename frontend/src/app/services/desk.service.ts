import { HttpClient } from '@angular/common/http';
import { inject, Injectable, signal } from '@angular/core';
import { API_URL } from '../environment';
import { Employee } from '../models';

@Injectable({ providedIn: 'root' })
export class DeskService {
  private http = inject(HttpClient);

  readonly rooms = [
    { id: 'A', name: 'Sala A', desks: ['A-1', 'A-2', 'A-3'] },
    { id: 'B', name: 'Sala B', desks: ['B-1', 'B-2', 'B-3', 'B-4'] },
    { id: 'C', name: 'Sala C', desks: ['C-1', 'C-2', 'C-3', 'C-4', 'C-5'] },
  ];

  employees = signal<Employee[]>([]);

  loadEmployees(): void {
    this.http
      .get<Employee[]>(`${API_URL}/employees`)
      .subscribe((list) => this.employees.set(list));
  }

  assignDesk(employeeId: number, deskId: string | null): void {
    this.http
      .put<Employee>(`${API_URL}/employees/${employeeId}/desk`, { deskId })
      .subscribe((updated) =>
        this.employees.update((list) => list.map((e) => (e.id === updated.id ? updated : e)))
      );
  }

  getOccupant(deskId: string): Employee | undefined {
    return this.employees().find((e) => e.deskId === deskId);
  }
}
