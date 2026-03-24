import { create } from 'zustand';
import { User, Vessel, Alert, Notification } from '@/types';

interface AuthStore {
  user: User | null;
  isAuthenticated: boolean;
  token: string | null;
  refreshToken: string | null;
  setUser: (user: User | null) => void;
  setTokens: (access: string, refresh: string) => void;
  logout: () => void;
  loadFromStorage: () => void;
}

interface VesselStore {
  vessels: Vessel[];
  selectedVessel: Vessel | null;
  setVessels: (vessels: Vessel[]) => void;
  setSelectedVessel: (vessel: Vessel | null) => void;
  addVessel: (vessel: Vessel) => void;
  updateVessel: (id: number, updates: Partial<Vessel>) => void;
  removeVessel: (id: number) => void;
}

interface AlertStore {
  alerts: Alert[];
  unreadCount: number;
  setAlerts: (alerts: Alert[]) => void;
  addAlert: (alert: Alert) => void;
  updateAlert: (id: number, updates: Partial<Alert>) => void;
  acknowledgeAlert: (id: number) => void;
  resolveAlert: (id: number) => void;
  setUnreadCount: (count: number) => void;
}

interface NotificationStore {
  notifications: Notification[];
  unreadCount: number;
  setNotifications: (notifications: Notification[]) => void;
  addNotification: (notification: Notification) => void;
  markAsRead: (id: number) => void;
  markAllAsRead: () => void;
  deleteNotification: (id: number) => void;
  setUnreadCount: (count: number) => void;
}

interface UIStore {
  isSidebarOpen: boolean;
  isDarkMode: boolean;
  toggleSidebar: () => void;
  toggleDarkMode: () => void;
}

export const useAuthStore = create<AuthStore>((set) => ({
  user: null,
  isAuthenticated: false,
  token: null,
  refreshToken: null,
  setUser: (user) => set({ user, isAuthenticated: user !== null }),
  setTokens: (access, refresh) => set({ token: access, refreshToken: refresh }),
  logout: () => set({ user: null, isAuthenticated: false, token: null, refreshToken: null }),
  loadFromStorage: () => {
    if (typeof window !== 'undefined') {
      const token = localStorage.getItem('access_token');
      const refreshToken = localStorage.getItem('refresh_token');
      const user = localStorage.getItem('user');
      set({
        token,
        refreshToken,
        user: user ? JSON.parse(user) : null,
        isAuthenticated: !!token,
      });
    }
  },
}));

export const useVesselStore = create<VesselStore>((set) => ({
  vessels: [],
  selectedVessel: null,
  setVessels: (vessels) => set({ vessels }),
  setSelectedVessel: (vessel) => set({ selectedVessel: vessel }),
  addVessel: (vessel) =>
    set((state) => ({
      vessels: [...state.vessels, vessel],
    })),
  updateVessel: (id, updates) =>
    set((state) => ({
      vessels: state.vessels.map((v) => (v.id === id ? { ...v, ...updates } : v)),
      selectedVessel:
        state.selectedVessel?.id === id ? { ...state.selectedVessel, ...updates } : state.selectedVessel,
    })),
  removeVessel: (id) =>
    set((state) => ({
      vessels: state.vessels.filter((v) => v.id !== id),
    })),
}));

export const useAlertStore = create<AlertStore>((set) => ({
  alerts: [],
  unreadCount: 0,
  setAlerts: (alerts) => set({ alerts }),
  addAlert: (alert) =>
    set((state) => ({
      alerts: [alert, ...state.alerts],
    })),
  updateAlert: (id, updates) =>
    set((state) => ({
      alerts: state.alerts.map((a) => (a.id === id ? { ...a, ...updates } : a)),
    })),
  acknowledgeAlert: (id) =>
    set((state) => ({
      alerts: state.alerts.map((a) =>
        a.id === id ? { ...a, status: 'acknowledged' as const } : a
      ),
    })),
  resolveAlert: (id) =>
    set((state) => ({
      alerts: state.alerts.map((a) =>
        a.id === id ? { ...a, status: 'resolved' as const } : a
      ),
    })),
  setUnreadCount: (count) => set({ unreadCount: count }),
}));

export const useNotificationStore = create<NotificationStore>((set) => ({
  notifications: [],
  unreadCount: 0,
  setNotifications: (notifications) => set({ notifications }),
  addNotification: (notification) =>
    set((state) => ({
      notifications: [notification, ...state.notifications],
      unreadCount: state.unreadCount + 1,
    })),
  markAsRead: (id) =>
    set((state) => ({
      notifications: state.notifications.map((n) =>
        n.id === id ? { ...n, is_read: true } : n
      ),
      unreadCount: Math.max(0, state.unreadCount - 1),
    })),
  markAllAsRead: () =>
    set((state) => ({
      notifications: state.notifications.map((n) => ({ ...n, is_read: true })),
      unreadCount: 0,
    })),
  deleteNotification: (id) =>
    set((state) => ({
      notifications: state.notifications.filter((n) => n.id !== id),
    })),
  setUnreadCount: (count) => set({ unreadCount: count }),
}));

export const useUIStore = create<UIStore>((set) => ({
  isSidebarOpen: true,
  isDarkMode: false,
  toggleSidebar: () => set((state) => ({ isSidebarOpen: !state.isSidebarOpen })),
  toggleDarkMode: () => set((state) => ({ isDarkMode: !state.isDarkMode })),
}));

