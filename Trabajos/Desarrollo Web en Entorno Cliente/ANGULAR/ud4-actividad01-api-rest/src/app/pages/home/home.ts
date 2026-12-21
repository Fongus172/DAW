import { Component, inject, signal } from "@angular/core";
import { Users } from "../../services/users";
import { IUser } from "../../interfaces/iuser.interface";
import { UserCard } from "../../components/user-card/user-card";

@Component({
    imports: [UserCard],
    selector: "app-home",
    styleUrl: "./home.css",
    templateUrl: "./home.html",
})
export class Home {
    private usersService = inject(Users);

    arrUsers = signal<IUser[]>([]);
    paginaActual = signal(1);
    totalPaginas = signal(1);

    ngOnInit(): void {
        this.cargarPagina(1);
    }

    cargarPagina(pagina: number): void {
        this.usersService.getAll(pagina).subscribe({
            next: (response) => {
                this.arrUsers.set(response.results);
                this.paginaActual.set(response.page);
                this.totalPaginas.set(response.total_pages);
            },
            error: () => {
                alert("No se han podido recuperar los usuarios");
            },
        });
    }
}
