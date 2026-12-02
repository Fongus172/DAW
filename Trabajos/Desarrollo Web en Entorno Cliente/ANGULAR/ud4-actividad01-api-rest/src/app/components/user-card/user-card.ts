import { Component, Input } from '@angular/core';
import { IUser } from '../../interfaces/iuser.interface';

@Component({
  imports: [],
  selector: 'app-user-card',
  styleUrl: './user-card.css',
  templateUrl: './user-card.html',
})
export class UserCard {
  @Input() miUsuario!: IUser;
}
