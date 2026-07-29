export interface User {
  id: string
  email: string
  full_name: string
  role: 'admin' | 'teacher' | 'secretary'
  school_id: string
  is_active: boolean
  created_at: string
  updated_at: string
}

export interface School {
  id: string
  name: string
  cnpj?: string
  phone?: string
  email?: string
  address?: string
  logo_url?: string
  is_active: boolean
  created_at: string
  updated_at: string
}

export interface Student {
  id: string
  school_id: string
  full_name: string
  photo_url?: string
  birth_date?: string
  gender?: string
  cpf?: string
  rg?: string
  guardian_name?: string
  guardian_cpf?: string
  phone?: string
  whatsapp?: string
  email?: string
  address?: string
  category_id?: string
  teacher_id?: string
  class_id?: string
  enrollment_date?: string
  status: string
  observations?: string
  medical_certificate_url?: string
  is_active: boolean
  created_at: string
  updated_at: string
}

export interface Teacher {
  id: string
  school_id: string
  full_name: string
  cpf?: string
  email?: string
  phone?: string
  specialty?: string
  categories?: string
  is_active: boolean
  created_at: string
  updated_at: string
}

export interface Category {
  id: string
  school_id: string
  name: string
  description?: string
  min_age?: string
  max_age?: string
  is_active: boolean
  created_at: string
  updated_at: string
}

export interface ClassItem {
  id: string
  school_id: string
  name: string
  days?: string
  schedule?: string
  max_students: number
  category_id?: string
  teacher_id?: string
  is_active: boolean
  created_at: string
  updated_at: string
}

export interface Attendance {
  id: string
  school_id: string
  student_id: string
  class_id: string
  date: string
  status: 'present' | 'absent' | 'justified'
  justification?: string
  created_at: string
}

export interface Financial {
  id: string
  school_id: string
  student_id: string
  amount: number
  due_date: string
  payment_date?: string
  status: 'pending' | 'paid' | 'overdue'
  observations?: string
  created_at: string
  updated_at: string
}

export interface Document {
  id: string
  school_id: string
  student_id: string
  document_type: string
  file_name: string
  file_url: string
  file_size?: string
  is_active: boolean
  created_at: string
}

export interface PaginatedResponse<T> {
  items: T[]
  total: number
  page: number
  per_page: number
  total_pages: number
}
