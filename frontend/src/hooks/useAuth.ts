import { useCallback } from 'react';
import { apiClient } from '@/services/api';
import { useAuthStore } from '@/store';

export const useAuth = () => {
  const user = useAuthStore((state) => state.user);
  const isAuthenticated = useAuthStore((state) => state.isAuthenticated);
  const setUser = useAuthStore((state) => state.setUser);
  const setTokens = useAuthStore((state) => state.setTokens);
  const logout = useAuthStore((state) => state.logout);

  const login = useCallback(
    async (username: string, password: string) => {
      const response = await apiClient.login(username, password);
      const { access, refresh, user } = response.data;
      setTokens(access, refresh);
      setUser(user);
      localStorage.setItem('access_token', access);
      localStorage.setItem('refresh_token', refresh);
      localStorage.setItem('user', JSON.stringify(user));
      return user;
    },
    [setTokens, setUser]
  );

  const register = useCallback(
    async (username: string, email: string, password: string, passwordConfirm: string) => {
      return await apiClient.register(username, email, password, passwordConfirm);
    },
    []
  );

  const handleLogout = useCallback(async () => {
    try {
      await apiClient.logout();
    } catch (error) {
      console.error('Logout error:', error);
    } finally {
      logout();
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
      localStorage.removeItem('user');
    }
  }, [logout]);

  return {
    user,
    isAuthenticated,
    login,
    register,
    logout: handleLogout,
  };
};

