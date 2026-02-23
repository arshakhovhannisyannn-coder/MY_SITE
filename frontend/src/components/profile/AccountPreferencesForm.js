import React from 'react';
import { useTranslation } from 'react-i18next';

const AccountPreferencesForm = () => {
  const { t } = useTranslation();

  return (
    <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6 md:p-8">
      <h2 className="text-2xl font-bold text-gray-900 mb-6">
        {t('profileSettings.tabs.preferences')}
      </h2>

      {/* Placeholder Content */}
      <div className="text-center py-12">
        <svg
          className="w-16 h-16 text-gray-300 mx-auto mb-4"
          fill="none"
          stroke="currentColor"
          viewBox="0 0 24 24"
        >
          <path
            strokeLinecap="round"
            strokeLinejoin="round"
            strokeWidth={1.5}
            d="M12 6V4m0 2a2 2 0 100 4m0-4a2 2 0 110 4m-6 8a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4m6 6v10m6-2a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4"
          />
        </svg>
        <h3 className="text-xl font-semibold text-gray-900 mb-2">
          {t('profileSettings.preferencesComingSoon')}
        </h3>
        <p className="text-gray-600 max-w-md mx-auto">
          {t('profileSettings.preferencesDescription')}
        </p>
      </div>

      {/* Future Features Hint */}
      <div className="mt-8 p-4 bg-blue-50 border border-blue-200 rounded-lg">
        <p className="text-sm text-blue-800">
          {t('profileSettings.futureFeatures')}
        </p>
      </div>
    </div>
  );
};

export default AccountPreferencesForm;
