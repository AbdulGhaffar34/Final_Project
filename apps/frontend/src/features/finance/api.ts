import { apiRequest } from "../../lib/api-client";

export interface FeeStructure {
  id: string;
  name: string;
  academic_year_id: string;
  semester_number: number;
  program_id: string;
  is_active: boolean;
  components: Array<{
    id: string;
    name: string;
    amount: number;
    component_type: string;
  }>;
}

export interface Scholarship {
  id: string;
  name: string;
  code: string;
  scholarship_type: "MERIT" | "NEED_BASED" | "SPECIAL";
  percentage: number;
  applies_to_components: string[];
  is_active: boolean;
}

export interface StudentFinancialAccount {
  id: string;
  student_user_id: string;
  total_invoiced: number;
  total_paid: number;
  total_scholarships: number;
  outstanding_balance: number;
}

export interface InvoiceInstallment {
  id: string;
  installment_number: number;
  amount: number;
  late_fee_amount: number;
  paid_amount: number;
  due_date: string;
  status: "PENDING" | "PARTIAL" | "PAID" | "OVERDUE";
}

export interface Invoice {
  id: string;
  invoice_number: string;
  student_user_id: string;
  program_id: string;
  total_amount: number;
  scholarship_amount: number;
  paid_amount: number;
  balance_amount: number;
  status: "DRAFT" | "ISSUED" | "PARTIALLY_PAID" | "PAID" | "CANCELLED" | "OVERDUE";
  due_date: string;
  created_at: string;
  items?: Array<{
    id: string;
    component_name: string;
    amount: number;
  }>;
  installments?: InvoiceInstallment[];
}

export interface PaymentIntent {
  id: string;
  student_user_id: string;
  invoice_id: string;
  installment_id?: string;
  amount: number;
  currency: string;
  provider: string;
  status: string;
}

export interface Payment {
  id: string;
  receipt_number: string;
  student_user_id: string;
  amount: number;
  currency: string;
  method: string;
  provider_transaction_id: string;
  status: string;
  created_at: string;
}

export interface RefundRequest {
  id: string;
  invoice_id: string;
  payment_id: string;
  student_user_id: string;
  amount: number;
  reason: string;
  status: "REQUESTED" | "APPROVED" | "REJECTED" | "COMPLETED";
  requested_by_user_id: string;
  approved_by_user_id?: string;
  created_at: string;
}

export interface ReconciliationBatch {
  id: string;
  filename: string;
  provider: string;
  status: "PENDING" | "PROCESSING" | "MATCHED" | "DISCREPANCY" | "COMPLETED";
  total_rows: number;
  matched_rows: number;
  exception_rows: number;
  items: Array<{ amount: number | string }>;
  created_at: string;
}

export interface TrialBalanceAccount {
  account_code: string;
  account_name: string;
  account_type: string;
  total_debit: number;
  total_credit: number;
}

export interface TrialBalance {
  as_of: string;
  total_debits: number;
  total_credits: number;
  is_balanced: boolean;
  items: TrialBalanceAccount[];
}

export interface FinanceSummary {
  total_billed: number;
  total_collected: number;
  total_outstanding: number;
  total_refunded: number;
  active_invoices_count: number;
  collection_rate: number;
}

export interface StudentPortalOverview {
  payment_simulation_available: boolean;
  account: StudentFinancialAccount;
  invoices: Invoice[];
  payments: Payment[];
  scholarships: Scholarship[];
}

// Finance API client calls
export interface BillingSelection {
  program_id: string;
  academic_year_id: string;
  semester_number: number;
  fee_structure_id: string;
  student_ids: string[];
  installments_count: number;
}

export interface BillingPreview {
  eligible_students_count: number;
  base_fee_per_student: string;
  estimated_total_billing: string;
}

export const financeApi = {
  getSummary: () => apiRequest<FinanceSummary>("/api/v1/finance/reports/summary"),

  // Fee Structures
  getFeeStructures: () => apiRequest<FeeStructure[]>("/api/v1/finance/fee-structures"),
  createFeeStructure: (payload: {
    name: string;
    academic_year_id: string;
    semester_number: number;
    program_id: string;
    components: Array<{ name: string; amount: number; component_type: string }>;
  }) =>
    apiRequest<FeeStructure>("/api/v1/finance/fee-structures", {
      method: "POST",
      body: JSON.stringify(payload)
    }),

  // Scholarships
  getScholarships: () => apiRequest<Scholarship[]>("/api/v1/finance/scholarships"),
  createScholarship: (payload: {
    name: string;
    code: string;
    scholarship_type: string;
    percentage: number;
    applies_to_components: string[];
  }) =>
    apiRequest<Scholarship>("/api/v1/finance/scholarships", {
      method: "POST",
      body: JSON.stringify(payload)
    }),
  awardScholarship: (payload: { scholarship_id: string; student_user_id: string; academic_year_id: string; semester_number: number }) =>
    apiRequest("/api/v1/finance/scholarships/awards", {
      method: "POST",
      body: JSON.stringify(payload)
    }),

  // Invoices
  getInvoices: (params?: { student_user_id?: string; status?: string }) => {
    const query = new URLSearchParams(params as Record<string, string>).toString();
    return apiRequest<Invoice[]>(`/api/v1/finance/invoices${query ? `?${query}` : ""}`);
  },
  getInvoiceDetails: (invoiceId: string) =>
    apiRequest<Invoice>(`/api/v1/finance/invoices/${invoiceId}`),
  previewBulkInvoices: (payload: BillingSelection) =>
    apiRequest<BillingPreview>("/api/v1/finance/invoices/bulk", {
      method: "POST",
      body: JSON.stringify({ ...payload, preview: true })
    }),
  generateBulkInvoices: (payload: BillingSelection) =>
    apiRequest<{ created_count: number; skipped_count: number; invoice_ids: string[] }>(
      "/api/v1/finance/invoices/bulk",
      { method: "POST", body: JSON.stringify({ ...payload, preview: false }) }
    ),

  // Payments
  getPayments: (studentId?: string) => {
    const query = studentId ? `?student_user_id=${studentId}` : "";
    return apiRequest<Payment[]>(`/api/v1/finance/payments${query}`);
  },
  createPaymentIntent: async (payload: {
    invoice_id: string;
    installment_id?: string;
    amount: number;
    provider: string;
  }) => {
    const result = await apiRequest<{ intent: PaymentIntent }>("/api/v1/finance/payments/intent", {
      method: "POST",
      body: JSON.stringify(payload)
    });
    return result.intent;
  },
  processPayment: (paymentIntentId: string) =>
    apiRequest<Payment>("/api/v1/finance/payments/simulate", {
      method: "POST",
      body: JSON.stringify({ payment_intent_id: paymentIntentId })
    }),

  // Refunds (Maker-Checker)
  getRefunds: () => apiRequest<RefundRequest[]>("/api/v1/finance/refunds"),
  requestRefund: (payload: { payment_id: string; amount: number; reason: string }) =>
    apiRequest<RefundRequest>("/api/v1/finance/refunds", {
      method: "POST",
      body: JSON.stringify(payload)
    }),
  approveRefund: (refundId: string) =>
    apiRequest<RefundRequest>(`/api/v1/finance/refunds/${refundId}/approve`, {
      method: "POST"
    }),
  rejectRefund: (refundId: string, reason: string) =>
    apiRequest<RefundRequest>(`/api/v1/finance/refunds/${refundId}/decision`, {
      method: "POST",
      body: JSON.stringify({ approved: false, notes: reason })
    }),

  // Reconciliation
  getReconciliationBatches: () => apiRequest<ReconciliationBatch[]>("/api/v1/finance/reconciliation/batches"),
  uploadSettlement: (provider: string, file: File) => {
    const body = new FormData();
    body.set("provider", provider);
    body.set("file", file);
    return apiRequest<ReconciliationBatch>("/api/v1/finance/reconciliation/upload", {
      method: "POST", body
    });
  },

  // Accounting & GL
  getTrialBalance: () => apiRequest<TrialBalance>("/api/v1/finance/accounting/trial-balance"),

  // Student Portal
  getStudentPortalOverview: () => apiRequest<StudentPortalOverview>("/api/v1/finance/portal/my-account")
};

