import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { useAuth } from '../../contexts/AuthContext';
import LanguageSwitcher from './LanguageSwitcher';

const Navbar = () => {
  const { t } = useTranslation();
  const { isAuthenticated, isProvider, logout } = useAuth();
  const navigate = useNavigate();
  const [isMenuOpen, setIsMenuOpen] = useState(false);

  const handleLogout = async () => {
    await logout();
    navigate('/login');
  };

  return (
    <nav className="bg-white border-b border-gray-100 sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16 items-center">
          
          {/* Logo */}
          <div className="flex items-center">
            <Link to="/" className="text-xl font-bold text-primary-600">
              EventHub
            </Link>
          </div>

          {/* Right side buttons */}
          <div className="flex items-center space-x-6">
            
            {/* Լեզուն առաջինն է */}
            <LanguageSwitcher />

            {/* Ծառայությունները լեզվից հետո է */}
            <Link
              to="/services"
              className="hidden md:block text-text-secondary hover:text-primary-600 text-sm font-medium transition-colors"
            >
              {t('nav.services', 'Ծառայություններ')}
            </Link>

            {isAuthenticated ? (
              <>
                <Link to={isProvider ? '/provider/dashboard' : '/dashboard'} className="hidden md:block text-text-secondary hover:text-primary-600 text-sm font-medium transition-colors">
                  {t('nav.dashboard')}
                </Link>
                <Link to="/profile" className="text-text-secondary hover:text-primary-600 transition-colors">
                  <svg className="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                  </svg>
                </Link>
                <button onClick={handleLogout} className="text-sm text-text-secondary hover:text-red-500 font-medium transition-colors">
                  {t('nav.logout')}
                </button>
              </>
            ) : (
              <>
                <Link to="/login" className="text-sm font-medium text-text-secondary hover:text-primary-600">
                  {t('auth.login')}
                </Link>
                <Link to="/register" className="bg-primary-600 hover:bg-primary-700 text-white px-5 py-2 rounded-full text-sm font-medium transition-colors shadow-sm">
                  {t('auth.register')}
                </Link>
              </>
            )}
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;