import { ComponentFixture, TestBed } from '@angular/core/testing';

import { LaboratoryConsoleComponent } from './laboratory-console.component';

describe('LaboratoryConsoleComponent', () => {
  let component: LaboratoryConsoleComponent;
  let fixture: ComponentFixture<LaboratoryConsoleComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [LaboratoryConsoleComponent]
    })
    .compileComponents();

    fixture = TestBed.createComponent(LaboratoryConsoleComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
