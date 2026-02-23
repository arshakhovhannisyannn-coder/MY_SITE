import React, { useState } from 'react';
import ProfileSettingsSidebar from '../components/profile/ProfileSettingsSidebar';
import PersonalInfoForm from '../components/profile/PersonalInfoForm';
import SecurityForm from '../components/profile/SecurityForm';
import { useTranslation } from 'react-i18next';

const ProfileSettings = () => {
  const { t } = useTranslation();
  const [activeTab, setActiveTab] = require('react').useState('personal'); // Կամ 'security'

  return (
    <div className="max-w-7xl mx-auto py-10 sm:px-6 lg:px-8 flex flex-col md:flex-row gap-8">
      {/* Ձախ կողմի Sidebar-ը */}
      <ProfileSettingsSidebar activeTab={activeTab} setActiveTab={setActiveTab} />

      {/* Աջ կողմի բովանդակությունը */}
      <div className="flex-1 bg-white shadow overflow-hidden sm:rounded-lg p-6">
        {activeTab === 'personal' && <PersonalInfoForm />}
        {activeTab === 'security' && <SecurityForm />}
      </div>
    </div>
  );
};

export default ProfileSettings;