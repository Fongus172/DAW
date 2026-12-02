import { Component, inject } from '@angular/core';
import { Users } from '../../services/users';
import { IUser } from '../../interfaces/iuser.interface';

@Component({
  imports: [],
  selector: 'app-home',
  styleUrl: './home.css',
  templateUrl: './home.html',
})
export class Home {
  private usersService = inject(Users);

  arrUsers: IUser[];

  constructor() {
    this.arrUsers = [];
  }

  ngOnInit(): void {
    this.usersService.getAll().subscribe((response) => {
      this.arrUsers = response.results;
      console.log(this.arrUsers);
    });
  }
}
