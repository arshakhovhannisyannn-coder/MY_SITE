import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { toast } from 'react-toastify';
import { useAuth } from '../contexts/AuthContext';
import servicesService from '../services/servicesService';

const AddService = () => {
  const { t } = useTranslation();
  const navigate = useNavigate();
  const { user, isProvider } = useAuth();

  const [formData, setFormData] = useState({
    title: '',
    description: '',
    category: '',
    event_types: [],
    pricing_type: 'package',
    base_price: '',
    max_price: '',
    price_details: '',
    location: '',
    city: '',
    state: '',
    country: '',
    service_areas: '',
    capacity: '',
    duration: '',
    features: '',
  });

  const [categories, setCategories] = useState([]);
  const [eventTypes, setEventTypes] = useState([]);
  const [loading, setLoading] = useState(false);
  const [fetchingData, setFetchingData] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [categoriesData, eventTypesData] = await Promise.all([
          servicesService.getCategories(),
          servicesService.getEventTypes()
        ]);

        const cats = categoriesData.results || categoriesData;
        const events = eventTypesData.results || eventTypesData;

        setCategories(cats);
        setEventTypes(events);

        // Pre-select provider's category if available
        if (user?.provider_profile?.service_category) {
          setFormData(prev => ({
            ...prev,
            category: user.provider_profile.service_category.id || user.provider_profile.service_category
          }));
        }
      } catch (error) {
        console.error('Error fetching data:', error);
        toast.error(t('errors.networkError'));
      } finally {
        setFetchingData(false);
      }
    };

    fetchData();
  }, [user, t]);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleEventTypeChange = (eventTypeId) => {
    setFormData(prev => {
      const currentTypes = prev.event_types;
      if (currentTypes.includes(eventTypeId)) {
        return {
          ...prev,
          event_types: currentTypes.filter(id => id !== eventTypeId)
        };
      } else {
        return {
          ...prev,
          event_types: [...currentTypes, eventTypeId]
        };
      }
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!formData.title.trim()) {
      toast.error(t('addService.titleRequired') || 'Title is required');
      return;
    }

    if (!formData.description.trim()) {
      toast.error(t('addService.descriptionRequired') || 'Description is required');
      return;
    }

    if (!formData.category) {
      toast.error(t('addService.categoryRequired') || 'Category is required');
      return;
    }

    if (formData.event_types.length === 0) {
      toast.error(t('addService.eventTypeRequired') || 'Select at least one event type');
      return;
    }

    if (!formData.base_price || parseFloat(formData.base_price) <= 0) {
      toast.error(t('addService.priceRequired') || 'Valid price is required');
      return;
    }

    if (!formData.city.trim() || !formData.country.trim()) {
      toast.error(t('addService.locationRequired') || 'City and country are required');
      return;
    }

    setLoading(true);

    try {
      const submitData = {
        title: formData.title,
        description: formData.description,
        category: parseInt(formData.category),
        event_types: formData.event_types.map(id => parseInt(id)),
        pricing_type: formData.pricing_type,
        base_price: formData.base_price,
        location: formData.location || `${formData.city}, ${formData.country}`,
        city: formData.city,
        state: formData.state,
        country: formData.country,
        service_areas: formData.service_areas || formData.city,
      };

      if (formData.max_price) {
        submitData.max_price = formData.max_price;
      }
      if (formData.price_details) {
        submitData.price_details = formData.price_details;
      }
      if (formData.capacity) {
        submitData.capacity = parseInt(formData.capacity);
      }
      if (formData.duration) {
        submitData.duration = formData.duration;
      }
      if (formData.features) {
        submitData.features = formData.features;
      }

      await servicesService.createService(submitData);
      toast.success(t('addService.success') || 'Service created successfully!');
      navigate('/services');
    } catch (error) {
      console.error('Error creating service:', error);
      const errors = error.response?.data;
      if (errors) {
        if (typeof errors === 'object') {
          Object.keys(errors).forEach((key) => {
            const errorMsg = Array.isArray(errors[key]) ? errors[key][0] : errors[key];
            toast.error(`${key}: ${errorMsg}`);
          });
        } else {
          toast.error(errors);
        }
      } else {
        toast.error(t('addService.failed') || 'Failed to create service');
      }
    } finally {
      setLoading(false);
    }
  };

  if (!isProvider) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-background-main">
        <div className="bg-white rounded-2xl shadow-card p-8 text-center max-w-md">
          <h2 className="text-2xl font-bold text-text-primary mb-4">
            {t('addService.providerOnly') || 'Provider Access Only'}
          </h2>
          <p className="text-text-secondary mb-6">
            {t('addService.providerOnlyDesc') || 'Only service providers can add services.'}
          </p>
          <button
            onClick={() => navigate('/services')}
            className="btn btn-primary"
          >
            {t('common.backToServices') || 'Back to Services'}
          </button>
        </div>
      </div>
    );
  }

  if (fetchingData) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-background-main">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-background-main py-8">
      <div className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="bg-white rounded-2xl shadow-card p-8">
          <h1 className="text-3xl font-bold text-text-primary mb-2">
            {t('addService.title') || 'Add New Service'}
          </h1>
          <p className="text-text-secondary mb-8">
            {t('addService.subtitle') || 'Fill in the details to create your service listing'}
          </p>

          <form onSubmit={handleSubmit} className="space-y-6">
            {/* Service Title */}
            <div>
              <label htmlFor="title" className="label">
                {t('addService.serviceTitle') || 'Service Title'} <span className="text-red-500">*</span>
              </label>
              <input
                id="title"
                name="title"
                type="text"
                required
                className="input-field"
                value={formData.title}
                onChange={handleChange}
                placeholder={t('addService.titlePlaceholder') || 'e.g., Professional Wedding DJ Services'}
              />
            </div>

            {/* Description */}
            <div>
              <label htmlFor="description" className="label">
                {t('addService.description') || 'Description'} <span className="text-red-500">*</span>
              </label>
              <textarea
                id="description"
                name="description"
                rows={4}
                required
                className="input-field resize-none"
                value={formData.description}
                onChange={handleChange}
                placeholder={t('addService.descriptionPlaceholder') || 'Describe your service in detail...'}
              />
            </div>

            {/* Category */}
            <div>
              <label htmlFor="category" className="label">
                {t('addService.category') || 'Category'} <span className="text-red-500">*</span>
              </label>
              <select
                id="category"
                name="category"
                required
                className="input-field"
                value={formData.category}
                onChange={handleChange}
              >
                <option value="">{t('addService.selectCategory') || 'Select a category'}</option>
                {categories.map((cat) => (
                  <option key={cat.id} value={cat.id}>
                    {cat.name}
                  </option>
                ))}
              </select>
            </div>

            {/* Event Types */}
            <div>
              <label className="label">
                {t('addService.eventTypes') || 'Event Types'} <span className="text-red-500">*</span>
              </label>
              <p className="text-sm text-text-muted mb-2">
                {t('addService.eventTypesHint') || 'Select the types of events you cater to'}
              </p>
              <div className="grid grid-cols-2 sm:grid-cols-3 gap-2">
                {eventTypes.map((eventType) => (
                  <label
                    key={eventType.id}
                    className={`flex items-center p-3 rounded-lg border cursor-pointer transition-colors ${
                      formData.event_types.includes(eventType.id)
                        ? 'border-primary-500 bg-primary-50 text-primary-700'
                        : 'border-gray-200 hover:border-gray-300'
                    }`}
                  >
                    <input
                      type="checkbox"
                      className="sr-only"
                      checked={formData.event_types.includes(eventType.id)}
                      onChange={() => handleEventTypeChange(eventType.id)}
                    />
                    <span className="text-sm font-medium">{eventType.name}</span>
                  </label>
                ))}
              </div>
            </div>

            {/* Pricing Section */}
            <div className="border-t pt-6">
              <h3 className="text-lg font-semibold text-text-primary mb-4">
                {t('addService.pricing') || 'Pricing'}
              </h3>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label htmlFor="pricing_type" className="label">
                    {t('addService.pricingType') || 'Pricing Type'}
                  </label>
                  <select
                    id="pricing_type"
                    name="pricing_type"
                    className="input-field"
                    value={formData.pricing_type}
                    onChange={handleChange}
                  >
                    <option value="hourly">{t('addService.hourly') || 'Hourly Rate'}</option>
                    <option value="daily">{t('addService.daily') || 'Daily Rate'}</option>
                    <option value="package">{t('addService.package') || 'Package Price'}</option>
                    <option value="custom">{t('addService.custom') || 'Custom Quote'}</option>
                  </select>
                </div>

                <div>
                  <label htmlFor="base_price" className="label">
                    {t('addService.basePrice') || 'Base Price'} <span className="text-red-500">*</span>
                  </label>
                  <input
                    id="base_price"
                    name="base_price"
                    type="number"
                    min="0"
                    step="0.01"
                    required
                    className="input-field"
                    value={formData.base_price}
                    onChange={handleChange}
                    placeholder="0.00"
                  />
                </div>

                <div>
                  <label htmlFor="max_price" className="label">
                    {t('addService.maxPrice') || 'Max Price'} ({t('common.optional') || 'optional'})
                  </label>
                  <input
                    id="max_price"
                    name="max_price"
                    type="number"
                    min="0"
                    step="0.01"
                    className="input-field"
                    value={formData.max_price}
                    onChange={handleChange}
                    placeholder="0.00"
                  />
                </div>

                <div>
                  <label htmlFor="price_details" className="label">
                    {t('addService.priceDetails') || 'Price Details'} ({t('common.optional') || 'optional'})
                  </label>
                  <input
                    id="price_details"
                    name="price_details"
                    type="text"
                    className="input-field"
                    value={formData.price_details}
                    onChange={handleChange}
                    placeholder={t('addService.priceDetailsPlaceholder') || 'e.g., Includes setup and equipment'}
                  />
                </div>
              </div>
            </div>

            {/* Location Section */}
            <div className="border-t pt-6">
              <h3 className="text-lg font-semibold text-text-primary mb-4">
                {t('addService.location') || 'Location'}
              </h3>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label htmlFor="city" className="label">
                    {t('addService.city') || 'City'} <span className="text-red-500">*</span>
                  </label>
                  <input
                    id="city"
                    name="city"
                    type="text"
                    required
                    className="input-field"
                    value={formData.city}
                    onChange={handleChange}
                  />
                </div>

                <div>
                  <label htmlFor="state" className="label">
                    {t('addService.state') || 'State/Province'} ({t('common.optional') || 'optional'})
                  </label>
                  <input
                    id="state"
                    name="state"
                    type="text"
                    className="input-field"
                    value={formData.state}
                    onChange={handleChange}
                  />
                </div>

                <div>
                  <label htmlFor="country" className="label">
                    {t('addService.country') || 'Country'} <span className="text-red-500">*</span>
                  </label>
                  <input
                    id="country"
                    name="country"
                    type="text"
                    required
                    className="input-field"
                    value={formData.country}
                    onChange={handleChange}
                  />
                </div>

                <div>
                  <label htmlFor="service_areas" className="label">
                    {t('addService.serviceAreas') || 'Service Areas'} ({t('common.optional') || 'optional'})
                  </label>
                  <input
                    id="service_areas"
                    name="service_areas"
                    type="text"
                    className="input-field"
                    value={formData.service_areas}
                    onChange={handleChange}
                    placeholder={t('addService.serviceAreasPlaceholder') || 'e.g., Manhattan, Brooklyn, Queens'}
                  />
                </div>
              </div>
            </div>

            {/* Additional Details */}
            <div className="border-t pt-6">
              <h3 className="text-lg font-semibold text-text-primary mb-4">
                {t('addService.additionalDetails') || 'Additional Details'} ({t('common.optional') || 'optional'})
              </h3>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label htmlFor="capacity" className="label">
                    {t('addService.capacity') || 'Capacity'}
                  </label>
                  <input
                    id="capacity"
                    name="capacity"
                    type="number"
                    min="0"
                    className="input-field"
                    value={formData.capacity}
                    onChange={handleChange}
                    placeholder={t('addService.capacityPlaceholder') || 'Max guests/attendees'}
                  />
                </div>

                <div>
                  <label htmlFor="duration" className="label">
                    {t('addService.duration') || 'Duration'}
                  </label>
                  <input
                    id="duration"
                    name="duration"
                    type="text"
                    className="input-field"
                    value={formData.duration}
                    onChange={handleChange}
                    placeholder={t('addService.durationPlaceholder') || 'e.g., 4-6 hours'}
                  />
                </div>
              </div>

              <div className="mt-4">
                <label htmlFor="features" className="label">
                  {t('addService.features') || 'Key Features'}
                </label>
                <textarea
                  id="features"
                  name="features"
                  rows={3}
                  className="input-field resize-none"
                  value={formData.features}
                  onChange={handleChange}
                  placeholder={t('addService.featuresPlaceholder') || 'List your key features (comma-separated)'}
                />
              </div>
            </div>

            {/* Submit Buttons */}
            <div className="border-t pt-6 flex gap-4">
              <button
                type="button"
                onClick={() => navigate(-1)}
                className="flex-1 btn btn-secondary py-3"
              >
                {t('common.cancel') || 'Cancel'}
              </button>
              <button
                type="submit"
                disabled={loading}
                className="flex-1 btn btn-primary py-3"
              >
                {loading ? (t('common.creating') || 'Creating...') : (t('addService.createService') || 'Create Service')}
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  );
};

export default AddService;
