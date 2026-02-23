import React from 'react';
import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { MapPinIcon, StarIcon, HeartIcon } from '@heroicons/react/24/outline';
import { HeartIcon as HeartSolidIcon, StarIcon as StarSolidIcon } from '@heroicons/react/24/solid';

const ServiceCard = ({ service, onToggleFavorite }) => {
  const { t } = useTranslation();
  const {
    slug,
    title,
    description,
    category,
    featured_image,
    base_price,
    max_price,
    pricing_type,
    city,
    state,
    average_rating,
    total_reviews,
    is_favorited,
    provider
  } = service;

  // Format price display
  const formatPrice = () => {
    if (pricing_type === 'custom') return t('services.customPricing');
    if (pricing_type === 'package') return `${t('services.from')} $${base_price}`;

    const priceLabel = pricing_type === 'hourly' ? t('services.perHour') : t('services.perDay');
    if (max_price && max_price !== base_price) {
      return `$${base_price} - $${max_price}`;
    }
    return `$${base_price}${priceLabel}`;
  };

  // Handle favorite toggle
  const handleFavoriteClick = (e) => {
    e.preventDefault();
    if (onToggleFavorite) {
      onToggleFavorite(service.id);
    }
  };

  return (
    <div className="bg-white rounded-2xl overflow-hidden shadow-card hover:shadow-card-hover transition-all duration-300 group">
      <Link to={`/services/${slug}`}>
        {/* Image */}
        <div className="relative overflow-hidden h-48 bg-gray-100">
          {featured_image ? (
            <img
              src={featured_image}
              alt={title}
              className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
            />
          ) : (
            <div className="w-full h-full flex items-center justify-center bg-gradient-to-br from-primary-50 to-primary-100">
              <span className="text-5xl">{category?.icon || '📋'}</span>
            </div>
          )}

          {/* Favorite Button */}
          <button
            onClick={handleFavoriteClick}
            className="absolute top-3 right-3 p-2 bg-white/90 backdrop-blur-sm rounded-full shadow-sm hover:bg-white transition-colors"
            aria-label="Toggle favorite"
          >
            {is_favorited ? (
              <HeartSolidIcon className="h-5 w-5 text-red-500" />
            ) : (
              <HeartIcon className="h-5 w-5 text-gray-500" />
            )}
          </button>
        </div>

        {/* Content */}
        <div className="p-5">
          {/* Rating */}
          <div className="flex items-center gap-1 mb-2">
            <StarSolidIcon className="h-4 w-4 text-star" />
            <span className="font-medium text-text-primary text-sm">
              {average_rating > 0 ? average_rating.toFixed(1) : '0.0'}
            </span>
            <span className="text-text-muted text-sm">
              ({total_reviews || 0} {total_reviews === 1 ? t('services.review') : t('services.reviews')})
            </span>
          </div>

          {/* Title */}
          <h3 className="font-semibold text-text-primary text-lg mb-1 line-clamp-1 group-hover:text-primary-600 transition-colors">
            {title}
          </h3>

          {/* Category/Provider */}
          <p className="text-text-secondary text-sm mb-1">
            {category?.name || 'Service'}
          </p>

          {/* Location */}
          {(city || state) && (
            <div className="flex items-center text-text-muted text-sm mb-3">
              <MapPinIcon className="h-4 w-4 mr-1" />
              <span>{city}{state && `, ${state}`}</span>
            </div>
          )}

          {/* Price and View Details */}
          <div className="flex items-center justify-between pt-3 border-t border-gray-100">
            <span className="font-semibold text-text-primary">
              {formatPrice()}
            </span>
            <span className="text-primary-600 hover:text-primary-700 font-medium text-sm transition-colors">
              {t('services.viewDetails')} →
            </span>
          </div>
        </div>
      </Link>
    </div>
  );
};

export default ServiceCard;
