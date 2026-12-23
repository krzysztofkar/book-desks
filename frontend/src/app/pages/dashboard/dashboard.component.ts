import { Component, computed, inject, OnInit, signal } from '@angular/core';
import { AuthService } from '../../services/auth.service';
import { DeskService } from '../../services/desk.service';

@Component({
  selector: 'app-dashboard',
  templateUrl: './dashboard.component.html',
})
export class DashboardComponent implements OnInit {
  auth = inject(AuthService);
  deskService = inject(DeskService);

  selectedRoomId = signal<string>('A');

  selectedRoom = computed(
    () => this.deskService.rooms.find((r) => r.id === this.selectedRoomId())!
  );

  ngOnInit(): void {
    this.auth.loadMe();
    this.deskService.loadEmployees();
  }
}
