import { Component, Input, inject } from '@angular/core';
import { IUser } from '../../interfaces/iuser.interface';
import { RouterLink } from '@angular/router';
import { Users } from '../../services/users';

@Component({
  imports: [RouterLink],
  selector: 'app-user-card',
  styleUrl: './user-card.css',
  templateUrl: './user-card.html',
})
export class UserCard {
  @Input() miUsuario!: IUser;

  private usersService = inject(Users);

  deleteUser(): void {
    const id = this.miUsuario._id;

    if (id == undefined) {
      return;
    }

    const confirmacion = confirm(
      'Deseas eliminar al usuario ' +
        this.miUsuario.first_name +
        ' ' +
        this.miUsuario.last_name +
        '?',
    );

    if (confirmacion) {
      this.usersService.deleteById(id).subscribe({
        next: (response) => {
          if ('error' in response) {
            alert(response.error);
          } else {
            alert('Usuario eliminado correctamente');
          }
        },
        error: () => {
          alert('No se ha podido eliminar al usuario');
        },
      });
    }
  }
}
