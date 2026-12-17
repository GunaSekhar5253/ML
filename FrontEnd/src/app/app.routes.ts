import { Routes } from '@angular/router';
import { LaboratoryConsoleComponent } from './features/laboratory-console/laboratory-console/laboratory-console.component';

export const routes: Routes = [
    {
        path: '',
        component: LaboratoryConsoleComponent
    },
    {
        path: '**',
        redirectTo: ''
    }
];
