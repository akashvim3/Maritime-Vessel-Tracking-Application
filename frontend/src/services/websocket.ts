import io from 'socket.io-client';

const WS_URL = process.env.NEXT_PUBLIC_WS_URL || 'ws://localhost:8000';

class WebSocketService {
  private socket: any = null;
  private listeners: Record<string, Function[]> = {};

  connect() {
    this.socket = io(WS_URL, {
      reconnection: true,
      reconnectionDelay: 1000,
      reconnectionDelayMax: 5000,
      reconnectionAttempts: 5,
    });

    this.socket.on('connect', () => {
      console.log('WebSocket connected');
      this.emit('connected');
    });

    this.socket.on('disconnect', () => {
      console.log('WebSocket disconnected');
      this.emit('disconnected');
    });

    this.socket.on('error', (error: any) => {
      console.error('WebSocket error:', error);
      this.emit('error', error);
    });
  }

  disconnect() {
    if (this.socket) {
      this.socket.disconnect();
      this.socket = null;
    }
  }

  on(event: string, callback: Function) {
    if (!this.listeners[event]) {
      this.listeners[event] = [];
    }
    this.listeners[event].push(callback);

    if (this.socket) {
      this.socket.on(event, (data: any) => {
        callback(data);
      });
    }
  }

  off(event: string, callback: Function) {
    if (this.listeners[event]) {
      this.listeners[event] = this.listeners[event].filter((cb) => cb !== callback);
    }
  }

  emit(event: string, data?: any) {
    if (this.socket) {
      this.socket.emit(event, data);
    }
    if (this.listeners[event]) {
      this.listeners[event].forEach((callback) => callback(data));
    }
  }

  // Vessel WebSocket methods
  subscribeToVessel(vesselId: number) {
    this.emit('subscribe_vessel', { vessel_id: vesselId });
  }

  unsubscribeFromVessel(vesselId: number) {
    this.emit('unsubscribe_vessel', { vessel_id: vesselId });
  }

  // Notification WebSocket methods
  markNotificationRead(notificationId: number) {
    this.emit('mark_read', { notification_id: notificationId });
  }

  markAllNotificationsRead() {
    this.emit('mark_all_read');
  }
}

export const wsService = new WebSocketService();

