import React from 'react';
import { useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { useAuth } from '../contexts/AuthContext'; // Համոզվիր, որ path-ը ճիշտ է
import { FiUser, FiMail, FiPhone, FiEdit2 } from 'react-icons/fi';

const Profile = () => {
  const { t } = useTranslation();
  const { user } = useAuth();
  const navigate = useNavigate();

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <div className="bg-white shadow-xl rounded-2xl overflow-hidden">
        {/* Header/Cover հատված */}
        <div className="h-32 bg-gradient-to-r dark:from-blue-600 dark:to-indigo-700"></div>
        
        <div className="relative px-8 pb-8">
          {/* Avatar */}
          <div className="relative -mt-16 mb-6">
            <div className="inline-block p-2 rounded-full bg-white shadow-lg">
              <div className="h-28 w-28 rounded-full bg-gray-200 flex items-center justify-center overflow-hidden">
                {user?.profile_picture ? (
                  <img src={user.profile_picture} alt="Profile" className="h-full w-full object-cover" />
                ) : (
                  <FiUser className="h-14 w-14 text-gray-400" />
                )}
              </div>
            </div>
          </div>

          {/* User Info */}
          <div className="mb-8">
            <h1 className="text-3xl font-bold text-gray-900">{user?.full_name || 'User Name'}</h1>
            <p className="text-blue-600 font-medium">{user?.user_type === 'Customer' ? t('roles.customer') : t('roles.provider')}</p>
          </div>

          {/* Details Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 border-t border-gray-100 pt-8">
            <div className="flex items-center space-x-4">
              <div className="p-3 bg-blue-50 rounded-lg text-blue-600">
                <FiMail size={20} />
              </div>
              <div>
                <p className="text-sm text-gray-500">{t('profile.email')}</p>
                <p className="font-semibold text-gray-800">{user?.email}</p>
              </div>
            </div>

            <div className="flex items-center space-x-4">
              <div className="p-3 bg-green-50 rounded-lg text-green-600">
                <FiPhone size={20} />
              </div>
              <div>
                <p className="text-sm text-gray-500">{t('profile.phone')}</p>
                <p className="font-semibold text-gray-800">{user?.phone_number || 'N/A'}</p>
              </div>
            </div>
          </div>

          {/* Action Button */}
          <div className="mt-10">
            <button
              onClick={() => navigate('/profile-settings')}
              className="flex items-center justify-center space-x-2 w-full md:w-auto px-8 py-3 bg-blue-600 hover:bg-blue-700 text-white font-bold rounded-xl transition-all shadow-lg hover:shadow-blue-200"
            >
              <FiEdit2 size={18} />
              <span>{t('profile.edit_button', 'Փոփոխել պրոֆիլը')}</span>
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Profile;