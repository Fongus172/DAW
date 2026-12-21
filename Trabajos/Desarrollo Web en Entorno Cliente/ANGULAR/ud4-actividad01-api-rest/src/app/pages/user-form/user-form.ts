import { ActivatedRoute } from "@angular/router";
import { Component, inject, signal } from "@angular/core";
import {
    ReactiveFormsModule,
    FormGroup,
    FormControl,
    Validators,
} from "@angular/forms";
import { Users } from "../../services/users";
import { IUser } from "../../interfaces/iuser.interface";

@Component({
    imports: [ReactiveFormsModule],
    selector: "app-user-form",
    styleUrl: "./user-form.css",
    templateUrl: "./user-form.html",
})
export class UserForm {
    private usersService = inject(Users);
    private activatedRoute = inject(ActivatedRoute);

    idUsuario = signal<string | null>(null);
    formularioListo = signal(false);

    modelForm: FormGroup;

    constructor() {
        this.modelForm = new FormGroup({
            first_name: new FormControl("", [
                Validators.required,
                Validators.pattern(/\S/),
            ]),
            last_name: new FormControl("", [
                Validators.required,
                Validators.pattern(/\S/),
            ]),
            username: new FormControl("", [
                Validators.required,
                Validators.pattern(/\S/),
            ]),
            email: new FormControl("", [Validators.required, Validators.email]),
            image: new FormControl("", [
                Validators.required,
                Validators.pattern(/^https?:\/\/[^\s/?#]+(?:[/?#]\S*)?$/i),
            ]),
            password: new FormControl("", [Validators.required]),
        });
    }

    ngOnInit(): void {
        this.activatedRoute.params.subscribe((params) => {
            this.idUsuario.set(params["id"] ?? null);
            this.formularioListo.set(false);
            this.modelForm.reset();

            const id = this.idUsuario();
            const passwordControl = this.modelForm.get("password");

            if (id != null) {
                passwordControl?.clearValidators();
                passwordControl?.updateValueAndValidity();

                this.usersService.getById(id).subscribe({
                    next: (response) => {
                        if ("error" in response) {
                            alert(response.error);
                        } else {
                            this.modelForm.setValue({
                                first_name: response.first_name,
                                last_name: response.last_name,
                                username: response.username,
                                email: response.email,
                                image: response.image ?? "",
                                password: "",
                            });

                            this.formularioListo.set(true);
                        }
                    },
                    error: () => {
                        alert("No se ha podido recuperar el usuario");
                    },
                });
            } else {
                passwordControl?.setValidators(Validators.required);
                passwordControl?.updateValueAndValidity();

                this.formularioListo.set(true);
            }
        });
    }

    getDataForm(): void {
        if (this.modelForm.invalid || !this.formularioListo()) {
            return;
        }

        const user: IUser = this.modelForm.value as IUser;
        const id = this.idUsuario();

        if (id != null) {
            if (!user.password) {
                delete user.password;
            }

            this.usersService.updateUser(id, user).subscribe({
                next: (response) => {
                    if ("error" in response) {
                        alert(response.error);
                    } else {
                        alert("Usuario actualizado correctamente");
                    }
                },
                error: () => {
                    alert("No se ha podido actualizar el usuario");
                },
            });
        } else {
            this.usersService.createUser(user).subscribe({
                next: (response) => {
                    if ("error" in response) {
                        alert(response.error);
                    } else {
                        alert("Usuario creado correctamente");
                    }
                },
                error: () => {
                    alert("No se ha podido crear el usuario");
                },
            });
        }
    }

    checkControl(controlName: string): boolean {
        const control = this.modelForm.get(controlName);

        if (control != null) {
            return control.invalid && control.touched;
        }

        return false;
    }
}
