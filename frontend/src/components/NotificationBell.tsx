// NotificationBell Component
'use client';

import { useEffect, useState } from 'react';
import Link from 'next/link';
import { Bell } from 'lucide-react';
import { useNotificationStore } from '@/store';
import { apiClient } from '@/services/api';
import { wsService } from '@/services/websocket';

export default function NotificationBell() {
  const unreadCount = useNotificationStore((state) => state.unreadCount);
  const setUnreadCount = useNotificationStore((state) => state.setUnreadCount);
  const [showDropdown, setShowDropdown] = useState(false);

  useEffect(() => {
    // Load initial unread count
    loadUnreadCount();

    // Listen for notification updates via WebSocket
    wsService.on('notification_count', (data: any) => {
      setUnreadCount(data.unread_count);
    });

    return () => {
      wsService.off('notification_count', () => {});
    };
  }, [setUnreadCount]);

  const loadUnreadCount = async () => {
    try {
      const response = await apiClient.getUnreadCount();
      setUnreadCount(response.data.unread_count);
    } catch (error) {
      console.error('Error loading unread count:', error);
    }
  };

  return (
    <div className="relative">
      <button
        onClick={() => setShowDropdown(!showDropdown)}
        className="relative p-2 hover:bg-blue-500/20 rounded-lg transition"
      >
        <Bell className="w-6 h-6 text-gray-300 hover:text-blue-400" />
        {unreadCount > 0 && (
          <span className="absolute top-0 right-0 w-5 h-5 bg-red-500 rounded-full text-xs font-bold text-white flex items-center justify-center">
            {unreadCount > 9 ? '9+' : unreadCount}
          </span>
        )}
      </button>

      {showDropdown && (
        <div className="absolute right-0 mt-2 w-80 bg-blue-950/95 backdrop-blur border border-blue-500/30 rounded-lg shadow-lg p-4 z-50">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-lg font-semibold text-white">Notifications</h3>
            <Link href="/notifications" className="text-blue-400 text-sm hover:text-blue-300">
              View All
            </Link>
          </div>
          {unreadCount === 0 ? (
            <p className="text-gray-400 text-center py-4">No new notifications</p>
          ) : (
            <p className="text-gray-400 text-sm">{unreadCount} unread notification{unreadCount !== 1 ? 's' : ''}</p>
          )}
        </div>
      )}
    </div>
  );
}

