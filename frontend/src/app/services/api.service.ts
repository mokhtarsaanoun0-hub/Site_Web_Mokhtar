import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../environments/environment';

@Injectable({
    providedIn: 'root'
})
export class ApiService {
    private baseUrl = environment.apiUrl;

    constructor(private http: HttpClient) { }

    getProfile(): Observable<any> {
        return this.http.get(`${this.baseUrl}/profile`);
    }

    getEducation(): Observable<any[]> {
        return this.http.get<any[]>(`${this.baseUrl}/education`);
    }

    getExperience(): Observable<any[]> {
        return this.http.get<any[]>(`${this.baseUrl}/experience`);
    }

    getSkills(): Observable<any> {
        return this.http.get(`${this.baseUrl}/skills`);
    }

    getProjects(): Observable<any[]> {
        return this.http.get<any[]>(`${this.baseUrl}/projects`);
    }

    getCertifications(): Observable<any[]> {
        return this.http.get<any[]>(`${this.baseUrl}/certifications`);
    }

    sendContact(data: { name: string; email: string; subject: string; message: string }): Observable<any> {
        return this.http.post(`${this.baseUrl}/contact`, data);
    }
}
