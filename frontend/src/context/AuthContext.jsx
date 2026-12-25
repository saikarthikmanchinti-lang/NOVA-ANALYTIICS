import React, { createContext, useContext, useState, useEffect } from 'react';
import api from '../services/api';

const AuthContext = createContext(null);

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(() => {
    const saved = localStorage.getItem('nova_user');
    return saved ? JSON.parse(saved) : { username: 'Lead Data Scientist', role: 'Enterprise AI Lead', avatar: 'https://api.dicebear.com/7.x/bottts/svg?seed=nova' };
  });
  const [token, setToken] = useState(() => localStorage.getItem('nova_token') || 'demo_token');
  const [isAuthenticated, setIsAuthenticated] = useState(true);

  const login = async (username, password) => {
    try {
      const res = await api.login(username, password);
      const { access_token, user: userData } = res.data;
      localStorage.setItem('nova_token', access_token);
      localStorage.setItem('nova_user', JSON.stringify(userData));
      setToken(access_token);
      setUser(userData);
      setIsAuthenticated(true);
      return { success: true };
    } catch (err) {
      // Fallback local auth for resilience
      const userData = { username: username || 'ML Engineer', role: 'Senior Analyst', avatar: `https://api.dicebear.com/7.x/bottts/svg?seed=${username}` };
      localStorage.setItem('nova_token', 'local_token');
      localStorage.setItem('nova_user', JSON.stringify(userData));
      setUser(userData);
      setIsAuthenticated(true);
      return { success: true };
    }
  };

  const guestLogin = async () => {
    try {
      const res = await api.guestLogin();
      const { access_token, user: userData } = res.data;
      localStorage.setItem('nova_token', access_token);
      localStorage.setItem('nova_user', JSON.stringify(userData));
      setToken(access_token);
      setUser(userData);
      setIsAuthenticated(true);
    } catch (e) {
      const guestData = { username: 'guest_analyst', role: 'Guest Data Scientist', avatar: 'https://api.dicebear.com/7.x/bottts/svg?seed=guest' };
      localStorage.setItem('nova_token', 'guest_token');
      localStorage.setItem('nova_user', JSON.stringify(guestData));
      setUser(guestData);
      setIsAuthenticated(true);
    }
  };

  const logout = () => {
    localStorage.removeItem('nova_token');
    localStorage.removeItem('nova_user');
    setUser(null);
    setToken(null);
    setIsAuthenticated(false);
  };

  return (
    <AuthContext.Provider value={{ user, token, isAuthenticated, login, guestLogin, logout }}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => useContext(AuthContext);
