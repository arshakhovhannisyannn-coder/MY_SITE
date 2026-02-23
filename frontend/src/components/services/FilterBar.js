import React from 'react';
import { useTranslation } from 'react-i18next';
import { MagnifyingGlassIcon, XMarkIcon } from '@heroicons/react/24/outline';

const FilterBar = ({ filters, onFilterChange, categories, eventTypes, onClearFilters }) => {
  const { t } = useTranslation();

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    onFilterChange({ ...filters, [name]: value });
  };

  const handleSelectChange = (e) => {
    const { name, value } = e.target;
    onFilterChange({ ...filters, [name]: value });
  };

  const hasActiveFilters = () => {
    return filters.search || filters.category || filters.event_type ||
           filters.city || filters.min_price || filters.max_price ||
           filters.min_rating || filters.pricing_type;
  };

  return (
    /* Հեռացրել ենք bg-white, shadow-card և p-6 դասերը, որպեսզի այն սիրուն տեղավորվի parent-ի մեջ */
    <div className="w-full">
      <div className="flex items-center justify-between mb-6">
        <h3 className="text-md font-medium text-text-secondary uppercase tracking-wider">
          {t('services.filterOptions')}
        </h3>
        {hasActiveFilters() && (
          <button
            onClick={onClearFilters}
            className="flex items-center space-x-1 text-sm text-red-500 hover:text-red-700 transition-colors"
          >
            <XMarkIcon className="h-4 w-4" />
            <span>{t('services.clearFilters')}</span>
          </button>
        )}
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {/* Search */}
        <div className="lg:col-span-2">
          <label className="label text-xs font-bold text-gray-500 mb-2 block uppercase">{t('common.search')}</label>
          <div className="relative">
            <input
              type="text"
              name="search"
              value={filters.search || ''}
              onChange={handleInputChange}
              placeholder={t('services.searchPlaceholder')}
              className="input-field pl-10 bg-gray-50 border-gray-200"
            />
            <MagnifyingGlassIcon className="h-5 w-5 text-gray-400 absolute left-3 top-1/2 transform -translate-y-1/2" />
          </div>
        </div>

        {/* Category */}
        <div>
          <label className="label text-xs font-bold text-gray-500 mb-2 block uppercase">{t('services.category')}</label>
          <select
            name="category"
            value={filters.category || ''}
            onChange={handleSelectChange}
            className="input-field bg-gray-50 border-gray-200"
          >
            <option value="">{t('services.allCategories')}</option>
            {(categories?.results || categories || []).map((category) => (
              <option key={category.id} value={category.slug}>
                {category.name}
              </option>
            ))}
          </select>
        </div>

        {/* Event Type */}
        <div>
          <label className="label text-xs font-bold text-gray-500 mb-2 block uppercase">{t('services.eventType')}</label>
          <select
            name="event_type"
            value={filters.event_type || ''}
            onChange={handleSelectChange}
            className="input-field bg-gray-50 border-gray-200"
          >
            <option value="">{t('services.allEventTypes')}</option>
            {(eventTypes?.results || eventTypes || []).map((eventType) => (
              <option key={eventType.id} value={eventType.slug}>
                {eventType.name}
              </option>
            ))}
          </select>
        </div>

        {/* City */}
        <div>
          <label className="label text-xs font-bold text-gray-500 mb-2 block uppercase">{t('services.city')}</label>
          <input
            type="text"
            name="city"
            value={filters.city || ''}
            onChange={handleInputChange}
            placeholder={t('services.enterCity')}
            className="input-field bg-gray-50 border-gray-200"
          />
        </div>

        {/* Pricing Type */}
        <div>
          <label className="label text-xs font-bold text-gray-500 mb-2 block uppercase">{t('services.pricingType')}</label>
          <select
            name="pricing_type"
            value={filters.pricing_type || ''}
            onChange={handleSelectChange}
            className="input-field bg-gray-50 border-gray-200"
          >
            <option value="">{t('services.allTypes')}</option>
            <option value="hourly">{t('services.hourly')}</option>
            <option value="daily">{t('services.daily')}</option>
            <option value="package">{t('services.package')}</option>
            <option value="custom">{t('services.custom')}</option>
          </select>
        </div>

        {/* Price Range */}
        <div className="lg:col-span-2 grid grid-cols-2 gap-2">
          <div>
            <label className="label text-xs font-bold text-gray-500 mb-2 block uppercase">{t('services.minPrice')}</label>
            <input
              type="number"
              name="min_price"
              value={filters.min_price || ''}
              onChange={handleInputChange}
              placeholder="Min"
              className="input-field bg-gray-50 border-gray-200"
            />
          </div>
          <div>
            <label className="label text-xs font-bold text-gray-500 mb-2 block uppercase">{t('services.maxPrice')}</label>
            <input
              type="number"
              name="max_price"
              value={filters.max_price || ''}
              onChange={handleInputChange}
              placeholder="Max"
              className="input-field bg-gray-50 border-gray-200"
            />
          </div>
        </div>

        {/* Sort Options */}
        <div>
          <label className="label text-xs font-bold text-gray-500 mb-2 block uppercase">{t('services.sortBy')}</label>
          <select
            name="ordering"
            value={filters.ordering || ''}
            onChange={handleSelectChange}
            className="input-field bg-gray-50 border-gray-200 shadow-sm"
          >
            <option value="">Default</option>
            <option value="-created_at">{t('services.sortNewest')}</option>
            <option value="-average_rating">{t('services.sortRating')}</option>
            <option value="base_price">{t('services.sortPriceLow')}</option>
            <option value="-base_price">{t('services.sortPriceHigh')}</option>
          </select>
        </div>
      </div>
    </div>
  );
};

export default FilterBar;