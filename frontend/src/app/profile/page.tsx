'use client';

import { useEffect, useState } from 'react';
import { useAuthStore } from '@/store';
import { useRouter } from 'next/navigation';
import { motion } from 'framer-motion';
import { User, Mail, Building2, Phone, LogOut } from 'lucide-react';
import { apiClient } from '@/services/api';

export default function ProfilePage() {
  const router = useRouter();
  const isAuthenticated = useAuthStore((state) => state.isAuthenticated);
  const user = useAuthStore((state) => state.user);
  const logout = useAuthStore((state) => state.logout);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (!isAuthenticated) {
      router.push('/login');
    }
  }, [isAuthenticated, router]);

  const handleLogout = async () => {
    try {
      await apiClient.logout();
      logout();
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
      localStorage.removeItem('user');
      router.push('/');
    } catch (error) {
      console.error('Logout error:', error);
    }
  };

  if (!isAuthenticated || !user) {
    return null;
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-maritime-dark to-blue-900 p-8">
      <div className="max-w-2xl mx-auto">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="mb-8"
        >
          <h1 className="text-4xl font-bold text-white mb-2">Profile</h1>
          <p className="text-gray-400">Manage your account settings</p>
        </motion.div>

        <motion.div
          initial={{ opacity: 0, scale: 0.95 }}
          animate={{ opacity: 1, scale: 1 }}
          className="maritime-card"
        >
          {/* Profile Header */}
          <div className="flex items-center gap-6 mb-8 pb-8 border-b border-blue-500/20">
            <div className="p-4 bg-gradient-to-br from-blue-500 to-blue-600 rounded-lg">
              <User className="w-8 h-8 text-white" />
            </div>
            <div>
              <h2 className="text-2xl font-bold text-white">
                {user.first_name || user.username}
              </h2>
              <p className="text-gray-400">@{user.username}</p>
            </div>
          </div>

          {/* Profile Information */}
          <div className="space-y-6 mb-8">
            <div className="flex items-center gap-4 p-4 bg-blue-500/10 rounded-lg">
              <Mail className="w-5 h-5 text-blue-400" />
              <div className="flex-1">
                <p className="text-xs text-gray-500 uppercase">Email</p>
                <p className="text-white font-semibold">{user.email}</p>
              </div>
            </div>

            {user.first_name && (
              <div className="flex items-center gap-4 p-4 bg-blue-500/10 rounded-lg">
                <User className="w-5 h-5 text-blue-400" />
                <div className="flex-1">
                  <p className="text-xs text-gray-500 uppercase">Full Name</p>
                  <p className="text-white font-semibold">
                    {user.first_name} {user.last_name}
                  </p>
                </div>
              </div>
            )}

            {user.profile?.company && (
              <div className="flex items-center gap-4 p-4 bg-blue-500/10 rounded-lg">
                <Building2 className="w-5 h-5 text-blue-400" />
                <div className="flex-1">
                  <p className="text-xs text-gray-500 uppercase">Company</p>
                  <p className="text-white font-semibold">{user.profile.company}</p>
                </div>
              </div>
            )}

            {user.profile?.role && (
              <div className="flex items-center gap-4 p-4 bg-blue-500/10 rounded-lg">
                <Building2 className="w-5 h-5 text-blue-400" />
                <div className="flex-1">
                  <p className="text-xs text-gray-500 uppercase">Role</p>
                  <p className="text-white font-semibold capitalize">
                    {user.profile.role}
                  </p>
                </div>
              </div>
            )}
          </div>

          {/* Action Buttons */}
          <div className="flex gap-4 pt-8 border-t border-blue-500/20">
            <button
              onClick={handleLogout}
              disabled={loading}
              className="flex items-center gap-2 flex-1 px-6 py-3 bg-gradient-to-r from-red-600 to-red-700 rounded-lg text-white font-semibold hover:from-red-700 hover:to-red-800 transition disabled:opacity-50"
            >
              <LogOut className="w-5 h-5" />
              {loading ? 'Logging out...' : 'Logout'}
            </button>
          </div>
        </motion.div>

        {/* Additional Info */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="maritime-card mt-8"
        >
          <h3 className="text-lg font-semibold text-white mb-4">Account Status</h3>
          <div className="space-y-3">
            <div className="flex justify-between">
              <span className="text-gray-400">Member Since</span>
              <span className="text-white">Today</span>
            </div>
            <div className="flex justify-between">
              <span className="text-gray-400">Account Status</span>
              <span className="text-green-400 font-semibold">Active</span>
            </div>
            <div className="flex justify-between">
              <span className="text-gray-400">Email Verified</span>
              <span className="text-green-400">✓</span>
            </div>
          </div>
        </motion.div>
      </div>
    </div>
  );
}

