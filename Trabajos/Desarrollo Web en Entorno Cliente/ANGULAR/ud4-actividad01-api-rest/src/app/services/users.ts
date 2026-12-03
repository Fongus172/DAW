import { IusersResponse } from './../interfaces/iusers-response.interface';
import { Service, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Service()
export class Users {
  private HttpClient = inject(HttpClient);
  private url: string = 'https://peticiones.online/api/users';

  getAll(page: number = 1): Observable<IusersResponse> {
    return this.HttpClient.get<IusersResponse>(this.url + '?page=' + page);
  }
}
