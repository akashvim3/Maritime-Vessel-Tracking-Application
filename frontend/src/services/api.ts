import axios, { AxiosInstance, AxiosError } from 'axios';
import { User, Vessel, Alert, Notification, ChatMessage, GeoFence } from '@/types';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';

class ApiClient {
  private instance: AxiosInstance;
  private token: string | null = null;

  constructor() {
    this.instance = axios.create({
      baseURL: API_URL,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Add token to requests
    this.instance.interceptors.request.use((config) => {
      const token = typeof window !== 'undefined' ? localStorage.getItem('access_token') : null;
      if (token) {
        config.headers.Authorization = `Bearer ${token}`;
      }
      return config;
    });

    // Handle errors
    this.instance.interceptors.response.use(
      (response) => response,
      (error: AxiosError) => {
        if (error.response?.status === 401) {
          // Clear token and redirect to login
          typeof window !== 'undefined' && localStorage.removeItem('access_token');
          typeof window !== 'undefined' && window.location.href = '/login';
        }
        return Promise.reject(error);
      }
    );
  }

  // Auth endpoints
  async register(username: string, email: string, password: string, passwordConfirm: string) {
    return this.instance.post<User>('/auth/register/', {
      username,
      email,
      password,
      password_confirm: passwordConfirm,
    });
  }

  async login(username: string, password: string) {
    return this.instance.post('/auth/login/', { username, password });
  }

  async logout() {
    return this.instance.post('/auth/logout/');
  }

  async getProfile() {
    return this.instance.get<User>('/auth/profile/');
  }

  async refreshToken(refresh: string) {
    return this.instance.post('/auth/refresh/', { refresh });
  }

  // Vessel endpoints
  async getVessels(params?: Record<string, any>) {
    return this.instance.get<any>('/vessels/', { params });
  }

  async getVessel(id: number) {
    return this.instance.get<Vessel>(`/vessels/${id}/`);
  }

  async createVessel(data: Partial<Vessel>) {
    return this.instance.post<Vessel>('/vessels/', data);
  }

  async updateVessel(id: number, data: Partial<Vessel>) {
    return this.instance.patch<Vessel>(`/vessels/${id}/`, data);
  }

  async getVesselRouteHistory(id: number, hours: number = 24) {
    return this.instance.get(`/vessels/${id}/route_history/`, { params: { hours } });
  }

  async getActiveVessels() {
    return this.instance.get<Vessel[]>('/vessels/active_vessels/');
  }

  async searchVesselsByLocation(lat: number, lng: number, radius: number = 10) {
    return this.instance.get<Vessel[]>('/vessels/search_by_location/', {
      params: { lat, lng, radius },
    });
  }

  // Alert endpoints
  async getAlerts(params?: Record<string, any>) {
    return this.instance.get<any>('/alerts/alerts/', { params });
  }

  async getAlert(id: number) {
    return this.instance.get<Alert>(`/alerts/alerts/${id}/`);
  }

  async createAlert(data: Partial<Alert>) {
    return this.instance.post<Alert>('/alerts/alerts/', data);
  }

  async acknowledgeAlert(id: number) {
    return this.instance.post(`/alerts/alerts/${id}/acknowledge/`);
  }

  async resolveAlert(id: number) {
    return this.instance.post(`/alerts/alerts/${id}/resolve/`);
  }

  async getActiveAlerts() {
    return this.instance.get<Alert[]>('/alerts/alerts/active_alerts/');
  }

  async getCriticalAlerts() {
    return this.instance.get<Alert[]>('/alerts/alerts/critical_alerts/');
  }

  // Geo-Fence endpoints
  async getGeoFences(params?: Record<string, any>) {
    return this.instance.get<any>('/alerts/geo-fences/', { params });
  }

  async createGeoFence(data: Partial<GeoFence>) {
    return this.instance.post<GeoFence>('/alerts/geo-fences/', data);
  }

  // Notification endpoints
  async getNotifications(params?: Record<string, any>) {
    return this.instance.get<any>('/notifications/', { params });
  }

  async markNotificationAsRead(id: number) {
    return this.instance.post(`/notifications/${id}/mark_as_read/`);
  }

  async markAllNotificationsAsRead() {
    return this.instance.post('/notifications/mark_all_as_read/');
  }

  async deleteNotification(id: number) {
    return this.instance.delete(`/notifications/${id}/`);
  }

  async getUnreadCount() {
    return this.instance.get<{ unread_count: number }>('/notifications/unread_count/');
  }

  // Chat endpoints
  async getChatMessages() {
    return this.instance.get<ChatMessage[]>('/chat/');
  }

  async sendChatMessage(message: string) {
    return this.instance.post<ChatMessage>('/chat/create/', { message });
  }

  // Health check
  async healthCheck() {
    return this.instance.get('/health/');
  }
}

export const apiClient = new ApiClient();

