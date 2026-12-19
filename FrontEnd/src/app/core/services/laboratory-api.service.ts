
import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

import {
  LaboratoryPredictionRequest,
  LaboratoryPredictionResponse,
  PatientLaboratoryRequest,
  PatientLaboratoryResponse,
  LaboratoryHistory
} from './models/laboratory.model';


@Injectable({
  providedIn: 'root'
})
export class LaboratoryApiService {

  private readonly baseUrl =
    'http://127.0.0.1:8000/api/laboratory';

  constructor(private http: HttpClient) { }

  // API 1: ML prediction only
  predictAnomaly(
    data: LaboratoryPredictionRequest
  ): Observable<LaboratoryPredictionResponse> {

    return this.http.post<LaboratoryPredictionResponse>(
      `${this.baseUrl}/predict`,
      data
    );
  }

  // API 2: ML prediction + save patient, sample and prediction
  analyzeLaboratory(
    data: PatientLaboratoryRequest
  ): Observable<PatientLaboratoryResponse> {

    return this.http.post<PatientLaboratoryResponse>(
      `${this.baseUrl}/analyze`,
      data
    );
  }
  getLaboratoryHistory(): Observable<LaboratoryHistory[]> {

    return this.http.get<LaboratoryHistory[]>(
      `${this.baseUrl}/history`
    );

  }
}
