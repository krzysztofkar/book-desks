import { Component, inject, OnInit } from '@angular/core';
import { AuthService } from '../../services/auth.service';
import { DeskService } from '../../services/desk.service';

@Component({
  selector: 'app-dashboard',
  templateUrl: './dashboard.component.html',
})
export class DashboardComponent implements OnInit {
  auth = inject(AuthService);
  deskService = inject(DeskService);

  ngOnInit(): void {
    this.auth.loadMe();
    this.deskService.loadEmployees();
  }
}
