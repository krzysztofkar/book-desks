import { CdkDrag, CdkDragDrop, CdkDropList, DragDropModule } from '@angular/cdk/drag-drop';
import { Component, computed, inject, OnInit, signal } from '@angular/core';
import { Employee } from '../../models';
import { AuthService } from '../../services/auth.service';
import { DeskService } from '../../services/desk.service';

@Component({
  selector: 'app-dashboard',
  imports: [DragDropModule],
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

  blockDrop = (): boolean => false;

  canDropOnDesk = (_drag: CdkDrag<Employee>, drop: CdkDropList<string>): boolean => {
    return !this.deskService.getOccupant(drop.data);
  };

  onDropOnDesk(event: CdkDragDrop<string>, deskId: string): void {
    this.deskService.assignDesk((event.item.data as Employee).id, deskId);
  }

  onDropRelease(event: CdkDragDrop<unknown>): void {
    this.deskService.assignDesk((event.item.data as Employee).id, null);
  }
}
