// User Types
export interface User {
  id: number;
  username: string;
  email: string;
  first_name: string;
  last_name: string;
  profile?: UserProfile;
}

export interface UserProfile {
  id: number;
  role: 'admin' | 'operator' | 'viewer';
  company: string;
  phone: string;
  avatar?: string;
  is_verified: boolean;
}

// Vessel Types
export interface Vessel {
  id: number;
  name: string;
  mmsi: string;
  imo: string;
  call_sign: string;
  vessel_type: string;
  flag: string;
  owner: string;
  latitude: number;
  longitude: number;
  coordinates?: {
    lat: number;
    lng: number;
  };
  speed: number;
  course: number;
  heading: number;
  destination: string;
  eta: string;
  status: string;
  last_position_update: string;
  is_active: boolean;
  data_source: string;
  created_at: string;
  updated_at: string;
}

export interface VesselRoute {
  id: number;
  latitude: number;
  longitude: number;
  speed: number;
  course: number;
  heading: number;
  timestamp: string;
}

// Alert Types
export interface Alert {
  id: number;
  vessel: number;
  vessel_name?: string;
  geo_fence?: number;
  geo_fence_name?: string;
  alert_type: string;
  severity: 'info' | 'warning' | 'critical';
  title: string;
  description: string;
  latitude?: number;
  longitude?: number;
  status: 'active' | 'acknowledged' | 'resolved' | 'dismissed';
  acknowledged_by?: number;
  acknowledged_at?: string;
  metadata?: Record<string, any>;
  created_at: string;
  updated_at: string;
}

export interface GeoFence {
  id: number;
  name: string;
  description: string;
  center_latitude: number;
  center_longitude: number;
  radius_nm: number;
  alert_type: string;
  severity: 'low' | 'medium' | 'high' | 'critical';
  is_active: boolean;
}

// Notification Types
export interface Notification {
  id: number;
  title: string;
  message: string;
  notification_type: string;
  severity: 'info' | 'warning' | 'critical';
  is_read: boolean;
  read_at?: string;
  alert?: number;
  alert_title?: string;
  created_at: string;
}

// Chat Types
export interface ChatMessage {
  id: number;
  message: string;
  response: string;
  message_type: string;
  username: string;
  created_at: string;
}

// API Response Types
export interface ApiResponse<T> {
  data: T;
  status: number;
  message?: string;
}

export interface PaginatedResponse<T> {
  count: number;
  next: string | null;
  previous: string | null;
  results: T[];
}

