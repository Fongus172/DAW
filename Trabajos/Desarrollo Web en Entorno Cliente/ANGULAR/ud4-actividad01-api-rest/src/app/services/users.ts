import { IUser } from './../interfaces/iuser.interface';
import { IusersResponse } from './../interfaces/iusers-response.interface';
import { Service, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Service()
export class Users {
  private httpClient = inject(HttpClient);
  private url: string = 'https://peticiones.online/api/users';

  getAll(page: number = 1): Observable<IusersResponse> {
    return this.httpClient.get<IusersResponse>(this.url + '?page=' + page);
  }

  getById(id: string): Observable<IUser | { error: string }> {
    return this.httpClient.get<IUser | { error: string }>(this.url + '/' + id);
  }

  deleteById(id: string): Observable<IUser | { error: string }> {
    return this.httpClient.delete<IUser | { error: string }>(this.url + '/' + id);
  }

  createUser(user: IUser): Observable<IUser | { error: string }> {
    return this.httpClient.post<IUser | { error: string }>(this.url, user);
  }

  updateUser(id: string, user: IUser): Observable<IUser | { error: string }> {
    return this.httpClient.put<IUser | { error: string }>(this.url + '/' + id, user);
  }
}
