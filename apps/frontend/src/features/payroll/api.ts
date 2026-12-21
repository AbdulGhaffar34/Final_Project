import { apiDownload, apiRequest } from "../../lib/api-client";

export interface EmployeePayrollProfile {
  id: string;
  full_name: string;
  employee_number: string;
  bank_name?: string;
  bank_account_number?: string;
  designation?: string;
  department_id?: string;
  is_active: boolean;
}

export interface SalaryComponent {
  id?: string;
  name: string;
  component_type: "ALLOWANCE" | "DEDUCTION";
  amount: number;
  is_percentage: boolean;
  percentage_value?: string;
}

export interface SalaryStructure {
  id: string;
  name: string;
  base_salary: number;
  employee_profile_id: string;
  effective_from: string;
  effective_to?: string;
  components: SalaryComponent[];
}

export interface PayrollPeriod {
  id: string;
  month: number;
  year: number;
  start_date: string;
  end_date: string;
  status: string;
}

export function formatPayrollPeriod(period: PayrollPeriod) {
  return new Intl.DateTimeFormat(undefined, { month: "long", year: "numeric", timeZone: "UTC" })
    .format(new Date(Date.UTC(period.year, period.month - 1, 1)));
}

export interface PayrollRunItem {
  id: string;
  employee_id: string;
  base_salary: number;
  gross_salary: number;
  total_allowances: number;
  total_deductions: number;
  net_salary: number;
  is_prorated: boolean;
}

export interface PayrollRun {
  id: string;
  period_id: string;
  run_number: string;
  status: "DRAFT" | "CALCULATED" | "APPROVED" | "DISBURSED" | "CANCELLED";
  total_gross: number;
  total_deductions: number;
  total_net: number;
  created_by_user_id: string;
  approved_by?: string;
  created_at: string;
  items?: PayrollRunItem[];
}

export interface Payslip {
  id: string;
  payslip_number: string;
  issue_date: string;
  gross_salary: string;
  net_salary: string;
  is_published: boolean;
  breakdown: {
    allowances?: Array<{ amount: string }>;
    deductions?: Array<{ amount: string }>;
  };
}

export interface DisbursementRecord {
  id: string;
  employee_profile_id: string;
  amount: number;
  bank_name: string;
  bank_account_number: string;
  status: "SUCCESS" | "FAILED";
  simulated_reference: string;
  error_message?: string;
  retry_count: number;
  last_retried_at?: string;
  reconciled: boolean;
  reconciled_at?: string;
  created_at: string;
}

export interface DisbursementBatch {
  id: string;
  payroll_run_id: string;
  batch_number: string;
  status: "COMPLETED" | "PARTIAL_FAILURE" | "FAILED" | "PENDING" | "PROCESSING";
  total_amount: number;
  total_employees: number;
  failed_count?: number;
  reconciled_count?: number;
  disbursed_at?: string;
  created_at: string;
  records?: DisbursementRecord[];
}

export interface BatchReconciliationResult {
  batch_id: string;
  batch_number: string;
  total_records: number;
  reconciled_count: number;
  failed_count: number;
  status: string;
  total_reconciled_amount: string | number;
}

export interface PayrollSummary {
  total_employees: number;
  active_runs_count: number;
  last_period_total_net: number;
  ytd_total_disbursed: number;
}

export const payrollApi = {
  getSummary: () => apiRequest<PayrollSummary>("/api/v1/payroll/reports/summary"),

  // Employee Profiles
  getProfiles: () => apiRequest<EmployeePayrollProfile[]>("/api/v1/payroll/profiles"),
  createProfile: (payload: {
    user_id: string;
    employee_number: string;
    full_name: string;
    email: string;
    bank_name?: string;
    bank_account_number: string;
    designation?: string;
    department_id?: string;
  }) =>
    apiRequest<EmployeePayrollProfile>("/api/v1/payroll/profiles", {
      method: "POST",
      body: JSON.stringify(payload)
    }),

  // Salary Structures
  getStructures: () => apiRequest<SalaryStructure[]>("/api/v1/payroll/structures"),
  createStructure: (payload: {
    employee_profile_id: string;
    effective_from: string;
    effective_to?: string;
    base_salary: number;
    components: SalaryComponent[];
  }) =>
    apiRequest<SalaryStructure>("/api/v1/payroll/structures", {
      method: "POST",
      body: JSON.stringify(payload)
    }),

  // Periods
  getPeriods: () => apiRequest<PayrollPeriod[]>("/api/v1/payroll/periods"),
  createPeriod: (payload: Pick<PayrollPeriod, "month" | "year" | "start_date" | "end_date">) =>
    apiRequest<PayrollPeriod>("/api/v1/payroll/periods", {
      method: "POST",
      body: JSON.stringify(payload)
    }),

  // Runs (with Maker-Checker approval)
  getRuns: () => apiRequest<PayrollRun[]>("/api/v1/payroll/runs"),
  getRunDetails: (runId: string) => apiRequest<PayrollRun>(`/api/v1/payroll/runs/${runId}`),
  calculateRun: (payload: { period_id: string }) =>
    apiRequest<PayrollRun>("/api/v1/payroll/runs", {
      method: "POST",
      body: JSON.stringify(payload)
    }),
  approveRun: (runId: string) =>
    apiRequest<PayrollRun>(`/api/v1/payroll/runs/${runId}/decision`, {
      method: "POST",
      body: JSON.stringify({ approved: true, notes: "Approved via Admin Payroll Workbench" })
    }),

  // Disbursements
  getDisbursements: () => apiRequest<DisbursementBatch[]>("/api/v1/payroll/disbursements/batches"),
  getBatchDetails: (batchId: string) =>
    apiRequest<DisbursementBatch>(`/api/v1/payroll/disbursements/batches/${batchId}`),
  executeDisbursement: (payload: { run_id: string; payment_rail?: string; simulate_failures?: boolean }) =>
    apiRequest<DisbursementBatch>(`/api/v1/payroll/disbursements/runs/${payload.run_id}/disburse`, {
      method: "POST",
      body: JSON.stringify({ simulate_failures: !!payload.simulate_failures })
    }),
  retryDisbursementRecord: (recordId: string, payload?: { corrected_bank_name?: string; corrected_account_number?: string }) =>
    apiRequest<DisbursementRecord>(`/api/v1/payroll/disbursements/records/${recordId}/retry`, {
      method: "POST",
      body: JSON.stringify(payload || {})
    }),
  reconcileDisbursementBatch: (batchId: string) =>
    apiRequest<BatchReconciliationResult>(`/api/v1/payroll/disbursements/batches/${batchId}/reconcile`, {
      method: "POST"
    }),

  // Self-service Payslips
  getMyPayslips: () => apiRequest<Payslip[]>("/api/v1/payroll/payslips/my-payslips"),
  getPayslipDetails: (payslipId: string) =>
    apiRequest<Payslip>(`/api/v1/payroll/payslips/${payslipId}`),
  downloadPayslip: (id: string) => apiDownload("/api/v1/payroll/payslips/" + id + "/download")
};
