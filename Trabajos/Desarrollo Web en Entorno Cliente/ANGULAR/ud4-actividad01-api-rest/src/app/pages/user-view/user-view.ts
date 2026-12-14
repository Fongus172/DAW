import { Component, inject, signal } from '@angular/core';
import { ActivatedRoute, RouterLink } from '@angular/router';
import { Users } from '../../services/users';
import { IUser } from '../../interfaces/iuser.interface';

@Component({
  imports: [RouterLink],
  selector: 'app-user-view',
  styleUrl: './user-view.css',
  templateUrl: './user-view.html',
})
export class UserView {
  private activatedRoute = inject(ActivatedRoute);
  private usersService = inject(Users);

  miUsuario = signal<IUser | null>(null);

  ngOnInit(): void {
    this.activatedRoute.params.subscribe((params) => {
      this.usersService.getById(params['id']).subscribe({
        next: (response) => {
          if ('error' in response) {
            alert(response.error);
          } else {
            this.miUsuario.set(response);
            //console.log(response);
          }
        },
        error: () => {
          alert('No se ha podido recuperar el usuario');
        },
      });
    });
  }

  deleteUser(): void {
    const usuario = this.miUsuario();

    if (usuario == null || usuario._id == undefined) {
      return;
    }

    const confirmacion = confirm(
      'Deseas eliminar al usuario ' + usuario.first_name + ' ' + usuario.last_name + '?',
    );

    if (confirmacion) {
      this.usersService.deleteById(usuario._id).subscribe({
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
