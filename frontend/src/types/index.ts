export interface User {
  id: number;
  username: string;
  email: string;
  first_name: string;
  last_name: string;
  role: 'admin' | 'agent' | 'rh' | 'moderator' | 'public' | 'technician';
  phone?: string;
  department?: string;
  is_2fa_enabled: boolean;
  created_at: string;
  updated_at: string;
}

export interface AuthResponse {
  user: User;
  token: string;
}

export interface Project {
  id: number;
  name: string;
  description: string;
  status: 'planning' | 'active' | 'on_hold' | 'completed' | 'cancelled';
  budget?: number;
  spent_amount: number;
  remaining_budget?: number;
  start_date: string;
  end_date?: string;
  responsible: string;
  department?: string;
  progress_percentage: number;
  is_public: boolean;
  created_at: string;
  updated_at: string;
}

export interface PublicReport {
  id: number;
  title: string;
  report_type: string;
  description: string;
  publication_date: string;
  file: string;
  file_size?: number;
  download_count: number;
  is_published: boolean;
  language: string;
  created_at: string;
  updated_at: string;
}

export interface Feedback {
  id: number;
  feedback_type: string;
  name: string;
  email: string;
  phone?: string;
  message: string;
  language: string;
  attachment?: string;
  status: string;
  response?: string;
  responded_by_name?: string;
  responded_at?: string;
  is_public: boolean;
  created_at: string;
  updated_at: string;
}

export interface Infrastructure {
  id: number;
  name: string;
  infrastructure_type: number;
  type_name: string;
  description: string;
  location: string;
  latitude?: number;
  longitude?: number;
  address?: string;
  status: string;
  priority: string;
  construction_date?: string;
  last_inspection_date?: string;
  responsible_department?: string;
  photo?: string;
  created_at: string;
  updated_at: string;
}

export interface Message {
  id: number;
  thread: number;
  sender: number;
  sender_name: string;
  sender_email: string;
  content: string;
  priority: string;
  is_read: boolean;
  created_at: string;
  updated_at: string;
}
