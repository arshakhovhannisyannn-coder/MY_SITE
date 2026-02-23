import React, { useState, useEffect } from 'react';
import { useSearchParams } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { toast } from 'react-toastify';
import servicesService from '../services/servicesService';
import ServiceCard from '../components/services/ServiceCard';
import FilterBar from '../components/services/FilterBar';
import { useAuth } from '../contexts/AuthContext';

const ServiceList = () => {
  const { t } = useTranslation();
  const [searchParams, setSearchParams] = useSearchParams();
  const { isAuthenticated } = useAuth();
  
  // ԿԱՐԵՎՈՐ: Սա պահում է զտիչների տեսանելիությունը
  const [showFilters, setShowFilters] = useState(false);

  const [services, setServices] = useState([]);
  const [categories, setCategories] = useState([]);
  const [eventTypes, setEventTypes] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [pagination, setPagination] = useState({ count: 0, next: null, previous: null });

  const [filters, setFilters] = useState({
    search: searchParams.get('search') || '',
    category: searchParams.get('category') || '',
    event_type: searchParams.get('event_type') || '',
    city: searchParams.get('city') || '',
    min_price: searchParams.get('min_price') || '',
    max_price: searchParams.get('max_price') || '',
    min_rating: searchParams.get('min_rating') || '',
    pricing_type: searchParams.get('pricing_type') || '',
    ordering: searchParams.get('ordering') || ''
  });

  // 1. Ստանում ենք կատեգորիաները
  useEffect(() => {
    const fetchOptions = async () => {
      try {
        const [cat, ev] = await Promise.all([
          servicesService.getCategories(),
          servicesService.getEventTypes()
        ]);
        setCategories(cat);
        setEventTypes(ev);
      } catch (err) { console.error("Filter fetch error:", err); }
    };
    fetchOptions();
  }, []);

  // 2. Ստանում ենք ծառայությունները (Բեքենդից)
  useEffect(() => {
    const fetchServices = async () => {
      setLoading(true);
      setError(null);
      try {
        const params = {};
        Object.keys(filters).forEach(key => { if (filters[key]) params[key] = filters[key]; });
        const data = await servicesService.getServices(params);
        setServices(data.results || data);
        setPagination({ count: data.count || 0, next: data.next, previous: data.previous });
      } catch (err) {
        setError(t('errors.networkError'));
      } finally {
        setLoading(false);
      }
    };
    fetchServices();
  }, [filters, t]);

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="max-w-7xl mx-auto px-4">
        
        {/* Վերնագիր */}
        <div className="text-center mb-12">
          <h1 className="text-4xl font-extrabold text-gray-900 mb-4">{t('services.title')}</h1>
          <p className="text-lg text-gray-600 max-w-2xl mx-auto">{t('services.subtitle')}</p>
        </div>

        {/* Զտիչների Կոճակ - Սա միշտ պետք է երևա */}
        <div className="flex justify-between items-center mb-6">
          <h2 className="text-xl font-semibold text-gray-800">
            {t('services.showing')} {services.length} {t('services.of')} {pagination.count}
          </h2>
          <button 
            onClick={() => setShowFilters(!showFilters)}
            className="flex items-center gap-2 px-6 py-2.5 bg-white border border-gray-200 rounded-full shadow-sm hover:shadow-md transition-all font-bold text-primary-600"
          >
            🔍 {t('services.filters')} {showFilters ? '▲' : '▼'}
          </button>
        </div>

        {/* Զտիչների Բլոկ */}
        <div className={`transition-all duration-500 ease-in-out overflow-hidden ${showFilters ? 'max-h-[1000px] opacity-100 mb-10' : 'max-h-0 opacity-0'}`}>
          <div className="bg-white p-8 rounded-3xl shadow-xl border border-blue-50">
            <FilterBar 
              filters={filters} 
              onFilterChange={setFilters} 
              categories={categories} 
              eventTypes={eventTypes} 
              onClearFilters={() => setFilters({search: '', category: '', event_type: '', city: '', min_price: '', max_price: '', min_rating: '', pricing_type: '', ordering: ''})} 
            />
          </div>
        </div>

        {/* Ծառայությունների Ցանկ կամ Loading */}
        {loading ? (
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 animate-pulse">
            {[1, 2, 3].map(i => <div key={i} className="h-64 bg-gray-200 rounded-2xl"></div>)}
          </div>
        ) : error ? (
          <div className="text-center text-red-500 py-10">{error}</div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {services.map(service => (
              <ServiceCard key={service.id} service={service} />
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default ServiceList;