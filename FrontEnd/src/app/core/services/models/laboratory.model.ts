
export interface LaboratoryResult {
  testName: string;
  value: number;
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
