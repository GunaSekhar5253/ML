
import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';

import {
  LaboratorySample,
  LaboratoryResult
} from '../../../core/services/models/laboratory.model';

@Component({
  selector: 'app-laboratory-console',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './laboratory-console.component.html',
  styleUrl: './laboratory-console.component.scss'
})
export class LaboratoryConsoleComponent {

  // Sample laboratory data
  sample: LaboratorySample = {
    patientId: 'PAT-1001',
    patientName: 'Demo Patient',
    sampleId: 'SMP-2026-001',
    collectedAt: '2026-12-08 08:30 AM',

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
        value: 13500,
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
      }
    ]
  };

  // Dynamically calculate laboratory result status
  getStatus(result: LaboratoryResult): string {

    if (result.value < result.minValue) {
      return 'Low';
    }

    if (result.value > result.maxValue) {
      return 'High';
    }

    return 'Normal';
  }

  // Calculate total abnormal results
  get abnormalCount(): number {

    return this.sample.results.filter(
      result => this.getStatus(result) !== 'Normal'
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
