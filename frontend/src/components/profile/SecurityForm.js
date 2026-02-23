import React, { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { toast } from 'react-toastify';
import api from '../../services/api';
import { FiLoader, FiEye, FiEyeOff } from 'react-icons/fi';

const SecurityForm = () => {
  const { t } = useTranslation();

  const [formData, setFormData] = useState({
    old_password: '',
    new_password: '',
    confirm_password: '',
  });

  const [showPasswords, setShowPasswords] = useState({
    old: false,
    new: false,
    confirm: false,
  });

  const [loading, setLoading] = useState(false);
  const [errors, setErrors] = useState({});

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
    // Clear error for this field when user starts typing
    if (errors[name]) {
      setErrors((prev) => ({
        ...prev,
        [name]: '',
      }));
    }
  };

  const togglePasswordVisibility = (field) => {
    setShowPasswords((prev) => ({
      ...prev,
      [field]: !prev[field],
    }));
  };

  const validateForm = () => {
    const newErrors = {};

    if (!formData.old_password) {
      newErrors.old_password = t('profileSettings.oldPasswordRequired');
    }

    if (!formData.new_password) {
      newErrors.new_password = t('profileSettings.newPasswordRequired');
    } else if (formData.new_password.length < 8) {
      newErrors.new_password = t('profileSettings.passwordMinLength');
    }

    if (formData.new_password !== formData.confirm_password) {
      newErrors.confirm_password = t('profileSettings.passwordMismatch');
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!validateForm()) {
      return;
    }

    try {
      setLoading(true);

      await api.post('/auth/change-password/', {
        old_password: formData.old_password,
        new_password: formData.new_password,
      });

      toast.success(t('profileSettings.passwordChangeSuccess'));

      // Clear form
      setFormData({
        old_password: '',
        new_password: '',
        confirm_password: '',
      });
    } catch (error) {
      console.error('Password change error:', error);
      const errorData = error.response?.data;

      if (errorData?.old_password) {
        setErrors((prev) => ({
          ...prev,
          old_password: errorData.old_password[0],
        }));
      } else {
        toast.error(errorData?.detail || t('profileSettings.passwordChangeError'));
      }
    } finally {
      setLoading(false);
    }
  };

  const PasswordInput = ({ field, label, name }) => (
    <div>
      <label htmlFor={name} className="block text-sm font-medium text-gray-700 mb-2">
        {label}
      </label>
      <div className="relative">
        <input
          id={name}
          type={showPasswords[field] ? 'text' : 'password'}
          name={name}
          value={formData[name]}
          onChange={handleInputChange}
          className={`w-full px-4 py-2 pr-10 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-colors ${
            errors[name] ? 'border-red-500' : 'border-gray-300'
          }`}
          placeholder={label}
          disabled={loading}
        />
        <button
          type="button"
          onClick={() => togglePasswordVisibility(field)}
          className="absolute right-3 top-1/2 -translate-y-1/2 text-gray-400 hover:text-gray-600"
        >
          {showPasswords[field] ? (
            <FiEyeOff className="w-5 h-5" />
          ) : (
            <FiEye className="w-5 h-5" />
          )}
        </button>
      </div>
      {errors[name] && <p className="mt-1 text-sm text-red-600">{errors[name]}</p>}
    </div>
  );

  return (
    <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6 md:p-8">
      <h2 className="text-2xl font-bold text-gray-900 mb-2">
        {t('profileSettings.tabs.security')}
      </h2>
      <p className="text-gray-600 mb-6">
        {t('profileSettings.securityDescription')}
      </p>

      <form onSubmit={handleSubmit} className="space-y-6 max-w-md">
        {/* Old Password */}
        <PasswordInput
          field="old"
          label={t('profileSettings.oldPassword')}
          name="old_password"
        />

        {/* New Password */}
        <PasswordInput
          field="new"
          label={t('profileSettings.newPassword')}
          name="new_password"
        />

        {/* Confirm Password */}
        <PasswordInput
          field="confirm"
          label={t('profileSettings.confirmPassword')}
          name="confirm_password"
        />

        {/* Submit Button */}
        <div className="flex justify-end pt-4 border-t border-gray-200">
          <button
            type="submit"
            disabled={loading}
            className="inline-flex items-center gap-2 px-6 py-2 bg-blue-600 text-white font-medium rounded-lg hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors"
          >
            {loading && <FiLoader className="w-4 h-4 animate-spin" />}
            {loading ? t('profileSettings.updating') : t('profileSettings.changePassword')}
          </button>
        </div>
      </form>

      {/* Security Tips */}
      <div className="mt-8 p-4 bg-amber-50 border border-amber-200 rounded-lg">
        <h3 className="font-semibold text-amber-900 mb-3">
          {t('profileSettings.securityTips')}
        </h3>
        <ul className="list-disc list-inside space-y-1 text-sm text-amber-800">
          <li>{t('profileSettings.tip1')}</li>
          <li>{t('profileSettings.tip2')}</li>
          <li>{t('profileSettings.tip3')}</li>
        </ul>
      </div>
    </div>
  );
};

export default SecurityForm;
