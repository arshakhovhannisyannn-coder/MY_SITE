import React from 'react';
import { useTranslation } from 'react-i18next';
import { FiUser, FiLock, FiSettings } from 'react-icons/fi';

const ProfileSettingsSidebar = ({ activeTab, setActiveTab }) => {
  const { t } = useTranslation();

  const tabs = [
    {
      id: 'personal',
      label: t('profileSettings.tabs.personalInfo'),
      icon: <FiUser className="w-5 h-5" />,
    },
    {
      id: 'security',
      label: t('profileSettings.tabs.security'),
      icon: <FiLock className="w-5 h-5" />,
    },
    {
      id: 'preferences',
      label: t('profileSettings.tabs.preferences'),
      icon: <FiSettings className="w-5 h-5" />,
    },
  ];

  return (
    <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-4 h-fit sticky top-4">
      <nav className="space-y-1">
        {tabs.map((tab) => (
          <button
            key={tab.id}
            onClick={() => setActiveTab(tab.id)}
            className={`w-full flex items-center gap-3 px-4 py-3 rounded-lg font-medium transition-colors ${
              activeTab === tab.id
                ? 'bg-blue-50 text-blue-600 border-l-4 border-blue-600'
                : 'text-gray-600 hover:bg-gray-50'
            }`}
          >
            {tab.icon}
            <span>{tab.label}</span>
          </button>
        ))}
      </nav>
    </div>
  );
};

export default ProfileSettingsSidebar;
