
import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

import {
  LaboratorySample,
  LaboratoryResult,
  LaboratoryPredictionResponse,
  LaboratoryPredictionRequest,
  PatientLaboratoryRequest,
  PatientLaboratoryResponse,
  LaboratoryHistory
} from '../../../core/services/models/laboratory.model';

import { LaboratoryApiService } from '../../../core/services/laboratory-api.service';

@Component({
  selector: 'app-laboratory-console',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './laboratory-console.component.html',
  styleUrl: './laboratory-console.component.scss'
})
export class LaboratoryConsoleComponent {

  constructor(
    private laboratoryApiService: LaboratoryApiService
  ) {
    this.loadLaboratoryHistory();
  }

  // Patient information
  patientCode = '';
  patientName = '';
  age: number | null = null;
  gender = '';

  // Sample information
  sampleCode = '';

  // ML prediction state
  prediction: LaboratoryPredictionResponse | null = null;
  isPredicting = false;
  predictionError = '';

  // Database save state
  isSaving = false;
  saveError = '';
  savedResult: PatientLaboratoryResponse | null = null;

  // Laboratory history
  history: LaboratoryHistory[] = [];

  isLoadingHistory = false;

  historyError = '';

  // Laboratory sample and default test values
  sample: LaboratorySample = {
    patientId: '',
    patientName: '',
    sampleId: '',
    collectedAt: '',

    results: [
      {
        testName: 'Hemoglobin',
        value: 14.2,
        unit: 'g/dL',
        referenceRange: '13 - 17',
        minValue: 13,
        maxValue: 17
      },
      {
        testName: 'WBC',
        value: 33500,
        unit: 'cells/µL',
        referenceRange: '4000 - 11000',
        minValue: 4000,
        maxValue: 11000
      },
      {
        testName: 'Platelets',
        value: 250000,
        unit: 'cells/µL',
        referenceRange: '150000 - 450000',
        minValue: 150000,
        maxValue: 450000
      },
      {
        testName: 'Glucose',
        value: 105,
        unit: 'mg/dL',
        referenceRange: '70 - 140',
        minValue: 70,
        maxValue: 140
      },
      {
        testName: 'Creatinine',
        value: 0.95,
        unit: 'mg/dL',
        referenceRange: '0.6 - 1.3',
        minValue: 0.6,
        maxValue: 1.3
      }
    ]
  };

  // Get laboratory values by test name
  private getLaboratoryValues():
    LaboratoryPredictionRequest | null {

    const getValue = (testName: string): number | undefined => {
      const value = this.sample.results.find(
        result =>
          result.testName.toLowerCase() === testName.toLowerCase()
      )?.value;
      return value ?? undefined;
    };

    const hemoglobin = getValue('Hemoglobin');
    const wbc = getValue('WBC');
    const platelets = getValue('Platelets');
    const glucose = getValue('Glucose');
    const creatinine = getValue('Creatinine');

    if (
      hemoglobin === undefined ||
      wbc === undefined ||
      platelets === undefined ||
      glucose === undefined ||
      creatinine === undefined
    ) {
      return null;
    }

    return {
      hemoglobin,
      wbc,
      platelets,
      glucose,
      creatinine
    };
  }

  // Run ML prediction only - does not save records
  runMLPrediction(): void {

    this.prediction = null;
    this.predictionError = '';

    const requestData = this.getLaboratoryValues();

    if (!requestData) {
      this.predictionError =
        'All five laboratory results are required for ML prediction.';
      return;
    }

    if (
      Object.values(requestData).some(
        value => !Number.isFinite(value) || value < 0
      )
    ) {
      this.predictionError =
        'Laboratory values must be valid non-negative numbers.';
      return;
    }

    this.isPredicting = true;

    this.laboratoryApiService
      .predictAnomaly(requestData)
      .subscribe({
        next: (response) => {
          this.prediction = response;
          this.isPredicting = false;
        },
        error: (error) => {
          console.error('ML prediction failed:', error);

          this.predictionError =
            'Unable to get ML prediction. Please check the backend connection.';

          this.isPredicting = false;
        }
      });
  }

  // Save patient, sample and ML prediction in MySQL
  saveAndAnalyze(): void {

    this.saveError = '';
    this.savedResult = null;
    this.prediction = null;
    this.predictionError = '';

    // Validate patient information
    if (!this.patientCode.trim() || !this.patientName.trim()) {
      this.saveError = 'Patient ID and patient name are required.';
      return;
    }

    if (!this.sampleCode.trim()) {
      this.saveError = 'Sample ID is required.';
      return;
    }

    if (
      this.age !== null &&
      (!Number.isInteger(this.age) || this.age < 0 || this.age > 120)
    ) {
      this.saveError = 'Please enter a valid age between 0 and 120.';
      return;
    }

    // Get the five laboratory values
    const labValues = this.getLaboratoryValues();

    if (!labValues) {
      this.saveError = 'All five laboratory results are required.';
      return;
    }

    if (
      Object.values(labValues).some(
        value => !Number.isFinite(value) || value < 0
      )
    ) {
      this.saveError =
        'Laboratory values must be valid non-negative numbers.';
      return;
    }

    // Prepare request matching FastAPI PatientLaboratoryRequest
    const requestData: PatientLaboratoryRequest = {
      patient_code: this.patientCode.trim(),
      patient_name: this.patientName.trim(),
      age: this.age,
      gender: this.gender || null,
      sample_code: this.sampleCode.trim(),
      ...labValues
    };

    this.isSaving = true;

    this.laboratoryApiService
      .analyzeLaboratory(requestData)
      .subscribe({
        next: (response) => {

          this.savedResult = response;

          // Update the dashboard with the saved information
          this.sample.patientId = response.patient_code;
          this.sample.patientName = response.patient_name;
          this.sample.sampleId = response.sample_code;
          this.sample.collectedAt = new Date().toLocaleString();

          // Reuse the ML result display
          this.prediction = {
            status: response.prediction_status,
            anomaly_score: response.anomaly_score,
            message: response.message
          };

          this.isSaving = false;
          this.clearForm();
        },

        error: (error) => {

          console.error('Save and analyze failed:', error);

          this.saveError =
            error?.error?.detail ||
            'Unable to save and analyze laboratory data. Please check the backend.';

          this.isSaving = false;
        }
      });
  }

  loadLaboratoryHistory(): void {

    this.isLoadingHistory = true;
    this.historyError = '';

    this.laboratoryApiService
      .getLaboratoryHistory()
      .subscribe({

        next: (response) => {
          this.history = response;
          this.isLoadingHistory = false;
        },

        error: (error) => {
          console.error('History loading failed:', error);

          this.historyError =
            'Unable to load laboratory history.';

          this.isLoadingHistory = false;
        }

      });

  }
  // Reference-range-based laboratory status
  getStatus(result: LaboratoryResult): string {

    if (result.value === null) {
      return 'Pending';
    }

    if (result.value < result.minValue) {
      return 'Low';
    }

    if (result.value > result.maxValue) {
      return 'High';
    }

    return 'Normal';
  }

  getResultPlaceholder(result: LaboratoryResult): string {
    const placeholders: Record<string, string> = {
      Hemoglobin: '14.2',
      WBC: '33500',
      Platelets: '250000',
      Glucose: '105',
      Creatinine: '0.95'
    };

    return placeholders[result.testName] ?? '';
  }

  private clearForm(): void {
    this.patientCode = '';
    this.patientName = '';
    this.age = null;
    this.gender = '';
    this.sampleCode = '';
    this.sample.patientId = '';
    this.sample.patientName = '';
    this.sample.sampleId = '';
    this.sample.collectedAt = '';
    this.sample.results.forEach(result => result.value = null);
  }

  // Calculate total abnormal results
  get abnormalCount(): number {
    return this.sample.results.filter(
      result => ['Low', 'High'].includes(this.getStatus(result))
    ).length;
  }

  // Calculate total laboratory tests
  get totalTests(): number {
    return this.sample.results.length;
  }

  // Calculate normal results
  get normalCount(): number {
    return this.sample.results.filter(
      result => this.getStatus(result) === 'Normal'
    ).length;
  }

  // Calculate low results
  get lowCount(): number {
    return this.sample.results.filter(
      result => this.getStatus(result) === 'Low'
    ).length;
  }

  // Calculate high results
  get highCount(): number {
    return this.sample.results.filter(
      result => this.getStatus(result) === 'High'
    ).length;
  }
}
