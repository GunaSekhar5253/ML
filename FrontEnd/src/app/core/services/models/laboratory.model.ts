
export interface LaboratoryResult {
  testName: string;
  value: number | null;
  unit: string;
  referenceRange: string;
  minValue: number;
  maxValue: number;
}

export interface LaboratorySample {
  patientId: string;
  patientName: string;
  sampleId: string;
  collectedAt: string;
  results: LaboratoryResult[];
}

// Request sent to Python FastAPI for ML prediction
export interface LaboratoryPredictionRequest {
  hemoglobin: number;
  wbc: number;
  platelets: number;
  glucose: number;
  creatinine: number;
}

// Response received from Python FastAPI for ML prediction
export interface LaboratoryPredictionResponse {
  status: 'Normal' | 'Anomaly';
  anomaly_score: number;
  message: string;
}

// Request sent to save patient, sample and prediction in MySQL
export interface PatientLaboratoryRequest {
  patient_code: string;
  patient_name: string;
  age?: number | null;
  gender?: string | null;

  sample_code: string;

  hemoglobin: number;
  wbc: number;
  platelets: number;
  glucose: number;
  creatinine: number;
}

// Response received after saving records in MySQL
export interface PatientLaboratoryResponse {
  patient_id: number;
  patient_code: string;
  patient_name: string;

  sample_id: number;
  sample_code: string;

  prediction_id: number;
  prediction_status: 'Normal' | 'Anomaly';
  anomaly_score: number;
  message: string;
}


export interface LaboratoryHistory {
  patient_id: number;
  patient_code: string;
  patient_name: string;
  age: number | null;
  gender: string | null;

  sample_id: number;
  sample_code: string;

  hemoglobin: number;
  wbc: number;
  platelets: number;
  glucose: number;
  creatinine: number;

  prediction_id: number;
  prediction_status: 'Normal' | 'Anomaly';
  anomaly_score: number;
  model_version: string | null;
}
