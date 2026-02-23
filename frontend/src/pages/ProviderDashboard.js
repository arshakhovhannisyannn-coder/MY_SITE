import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { useAuth } from '../contexts/AuthContext';
import servicesService from '../services/servicesService';

const ProviderDashboard = () => {
  const { t } = useTranslation();
  const { user } = useAuth();
  const [myServices, setMyServices] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchMyServices = async () => {
      try {
        const response = await servicesService.getMyServices();
        setMyServices(response.results || response || []);
      } catch (error) {
        console.error('Error fetching services:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchMyServices();
  }, []);

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="flex justify-between items-center mb-8">
        <h1 className="text-3xl font-bold">{t('provider.dashboard') || 'Provider Dashboard'}</h1>
        <Link
          to="/provider/add-service"
          className="btn btn-primary flex items-center gap-2"
        >
          <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
          </svg>
          {t('provider.addService') || 'Add Service'}
        </Link>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
        <div className="card">
          <h3 className="text-lg font-semibold mb-2">{t('provider.pendingRequests') || 'Pending Requests'}</h3>
          <p className="text-3xl font-bold text-primary-600">0</p>
        </div>
        <div className="card">
          <h3 className="text-lg font-semibold mb-2">{t('provider.confirmedBookings') || 'Confirmed Bookings'}</h3>
          <p className="text-3xl font-bold text-primary-600">0</p>
        </div>
        <div className="card">
          <h3 className="text-lg font-semibold mb-2">{t('provider.totalReviews') || 'Total Reviews'}</h3>
          <p className="text-3xl font-bold text-primary-600">0</p>
        </div>
        <div className="card">
          <h3 className="text-lg font-semibold mb-2">{t('provider.averageRating') || 'Average Rating'}</h3>
          <p className="text-3xl font-bold text-primary-600">0.0</p>
        </div>
      </div>

      <div className="card mb-6">
        <div className="flex justify-between items-center mb-4">
          <h2 className="text-2xl font-bold">{t('provider.myServices') || 'My Services'}</h2>
          <Link to="/provider/add-service" className="text-primary-600 hover:text-primary-700 text-sm font-medium">
            {t('provider.addNew') || '+ Add New'}
          </Link>
        </div>

        {loading ? (
          <div className="flex justify-center py-8">
            <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-600"></div>
          </div>
        ) : myServices.length === 0 ? (
          <div className="text-center py-8">
            <div className="text-4xl mb-4">📦</div>
            <p className="text-gray-600 mb-4">{t('provider.noServices') || 'You haven\'t added any services yet.'}</p>
            <Link to="/provider/add-service" className="btn btn-primary">
              {t('provider.addFirstService') || 'Add Your First Service'}
            </Link>
          </div>
        ) : (
          <div className="space-y-4">
            {myServices.map((service) => (
              <div key={service.id} className="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
                <div className="flex items-center gap-4">
                  {service.featured_image ? (
                    <img
                      src={service.featured_image}
                      alt={service.title}
                      className="w-16 h-16 object-cover rounded-lg"
                    />
                  ) : (
                    <div className="w-16 h-16 bg-gray-200 rounded-lg flex items-center justify-center">
                      <svg className="w-8 h-8 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
                      </svg>
                    </div>
                  )}
                  <div>
                    <h3 className="font-semibold text-text-primary">{service.title}</h3>
                    <p className="text-sm text-text-secondary">
                      {service.category?.name} • ${service.base_price}
                    </p>
                  </div>
                </div>
                <div className="flex items-center gap-2">
                  <span className={`px-2 py-1 text-xs rounded-full ${
                    service.status === 'published' ? 'bg-green-100 text-green-800' :
                    service.status === 'draft' ? 'bg-yellow-100 text-yellow-800' :
                    'bg-gray-100 text-gray-800'
                  }`}>
                    {service.status}
                  </span>
                  <Link
                    to={`/services/${service.slug}`}
                    className="text-primary-600 hover:text-primary-700 text-sm"
                  >
                    {t('common.view') || 'View'}
                  </Link>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      <div className="card">
        <h2 className="text-2xl font-bold mb-4">{t('provider.recentBookings') || 'Recent Bookings'}</h2>
        <p className="text-gray-600">{t('provider.bookingsComingSoon') || 'Booking requests - coming soon'}</p>
      </div>
    </div>
  );
};

export default ProviderDashboard;
