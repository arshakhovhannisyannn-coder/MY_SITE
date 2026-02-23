import React from 'react';
import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';

const Home = () => {
  const { t } = useTranslation();

  // Categories with icons and colors matching Figma design
  const categories = [
    { key: 'dj', icon: '🎵', label: 'DJs', color: 'bg-blue-100', iconColor: 'text-blue-500' },
    { key: 'photography', icon: '📷', label: t('categories.photography'), color: 'bg-pink-100', iconColor: 'text-pink-500' },
    { key: 'singer', icon: '🎤', label: 'Singers', color: 'bg-pink-50', iconColor: 'text-pink-400' },
    { key: 'music', icon: '🎸', label: 'Musicians', color: 'bg-green-100', iconColor: 'text-green-500' },
    { key: 'dancer', icon: '💃', label: 'Dancers', color: 'bg-indigo-100', iconColor: 'text-indigo-500' },
    { key: 'transportation', icon: '🚗', label: t('categories.transportation'), color: 'bg-cyan-100', iconColor: 'text-cyan-500' },
    { key: 'decoration', icon: '🎨', label: t('categories.decoration'), color: 'bg-yellow-100', iconColor: 'text-yellow-500' },
    { key: 'entertainment', icon: '🎭', label: t('categories.entertainment'), color: 'bg-red-100', iconColor: 'text-red-400' },
  ];

  // Sample testimonials matching Figma design
  const testimonials = [
    {
      initials: 'JM',
      name: 'Jessica Martin',
      event: 'Wedding in New York',
      rating: 5,
      text: '"EventHub made finding our wedding photographer so easy! The process was seamless and the quality of professionals was outstanding. Highly recommend!"',
    },
    {
      initials: 'MC',
      name: 'Michael Chen',
      event: 'Tech Conference',
      rating: 5,
      text: '"We\'ve booked multiple DJs and event hosts through EventHub. The platform is reliable, and the vendors are top-notch. Great experience every time."',
    },
    {
      initials: 'SJ',
      name: 'Sarah Johnson',
      event: 'Sweet 16 Party',
      rating: 5,
      text: '"The variety of services available is incredible. We found the perfect dancer troupe for my daughter\'s sweet 16. Everyone was professional and talented!"',
    },
    {
      initials: 'DR',
      name: 'David Rodriguez',
      event: 'Multiple Events',
      rating: 5,
      text: '"As a professional event planner, EventHub has become my go-to resource. The quality of vendors and ease of booking saves me so much time."',
    },
  ];

  // Sample featured professionals
  const professionals = [
    {
      name: 'DJ Marcus Cole',
      category: 'Event DJ',
      location: 'New York, NY',
      reviews: 127,
      rating: 4.9,
      price: '$300 - $800',
      image: 'https://images.unsplash.com/photo-1571266028243-e4733b0f0bb0?w=400&h=300&fit=crop',
    },
    {
      name: 'Sarah Mitchell',
      category: 'Wedding Photographer',
      location: 'Los Angeles, CA',
      reviews: 203,
      rating: 5.0,
      price: '$1,200 - $3,500',
      image: 'https://images.unsplash.com/photo-1606216794074-735e91aa2c92?w=400&h=300&fit=crop',
    },
    {
      name: 'Alex Rivera',
      category: 'Singer & Performer',
      location: 'Miami, FL',
      reviews: 89,
      rating: 4.8,
      price: '$400 - $1,200',
      image: 'https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?w=400&h=300&fit=crop',
    },
  ];

  return (
    <div className="bg-background-main">
      {/* Hero Section - matching Figma */}
      <section className="bg-white py-16 md:py-24">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <h1 className="text-4xl md:text-5xl lg:text-6xl font-bold text-text-primary mb-6">
            {t('home.heroTitle')}{' '}
            <span className="text-primary-600">{t('home.heroSubtitle')}</span>
          </h1>
          <p className="text-lg md:text-xl text-text-secondary max-w-3xl mx-auto mb-10">
            {t('home.heroDescription')}
          </p>

          {/* Search Box - matching Figma */}
          <div className="max-w-3xl mx-auto">
            <div className="bg-white rounded-2xl shadow-search p-2 flex flex-col md:flex-row gap-2">
              <div className="flex-1 relative">
                <div className="absolute inset-y-0 left-3 flex items-center pointer-events-none">
                  <svg className="w-5 h-5 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
                  </svg>
                </div>
                <select className="w-full pl-10 pr-4 py-3 border-0 rounded-xl text-text-secondary focus:ring-0 bg-transparent appearance-none cursor-pointer">
                  <option>{t('services.category')}</option>
                  <option>DJs</option>
                  <option>{t('categories.photography')}</option>
                  <option>{t('categories.catering')}</option>
                  <option>{t('categories.venues')}</option>
                </select>
              </div>
              <div className="flex-1 relative">
                <div className="absolute inset-y-0 left-3 flex items-center pointer-events-none">
                  <svg className="w-5 h-5 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                  </svg>
                </div>
                <input
                  type="text"
                  placeholder={t('services.enterCity')}
                  className="w-full pl-10 pr-4 py-3 border-0 rounded-xl text-text-primary placeholder-text-muted focus:ring-0"
                />
              </div>
              <Link
                to="/services"
                className="bg-primary-600 hover:bg-primary-700 text-white px-8 py-3 rounded-xl font-medium transition-colors"
              >
                {t('common.search')}
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* Browse by Service - matching Figma */}
      <section className="py-16 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="section-title">{t('home.popularCategories')}</h2>
          <p className="section-subtitle mb-12">
            Explore our curated categories of professional event services
          </p>

          <div className="grid grid-cols-2 sm:grid-cols-4 lg:grid-cols-8 gap-6">
            {categories?.map((category) => (
              <Link
                key={category.key}
                to={`/services?category=${category.key}`}
                className="flex flex-col items-center group"
              >
                <div className={`category-icon ${category.color} mb-3`}>
                  <span className="text-2xl">{category.icon}</span>
                </div>
                <span className="text-sm font-medium text-text-primary group-hover:text-primary-600 transition-colors">
                  {category.label}
                </span>
              </Link>
            ))}
          </div>
        </div>
      </section>

      {/* Top Rated Professionals - matching Figma */}
      <section className="py-16 bg-background-main">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="section-title">{t('home.featuredServices')}</h2>
          <p className="section-subtitle mb-12">
            Handpicked experts trusted by thousands of satisfied clients
          </p>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {professionals.map((pro, index) => (
              <div key={index} className="bg-white rounded-2xl overflow-hidden shadow-card hover:shadow-card-hover transition-shadow">
                <div className="relative h-48">
                  <img
                    src={pro.image}
                    alt={pro.name}
                    className="w-full h-full object-cover"
                  />
                </div>
                <div className="p-5">
                  <div className="flex items-center gap-1 mb-2">
                    <span className="text-star">★</span>
                    <span className="font-medium text-text-primary">{pro.rating}</span>
                    <span className="text-text-muted text-sm">({pro.reviews} {t('services.reviews')})</span>
                  </div>
                  <h3 className="font-semibold text-text-primary text-lg mb-1">{pro.name}</h3>
                  <p className="text-text-secondary text-sm mb-1">{pro.category}</p>
                  <p className="text-text-muted text-sm mb-3">{pro.location}</p>
                  <div className="flex items-center justify-between">
                    <span className="font-semibold text-text-primary">{pro.price}</span>
                    <Link
                      to="/services"
                      className="text-primary-600 hover:text-primary-700 font-medium text-sm transition-colors"
                    >
                      {t('services.viewDetails')} →
                    </Link>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* What Our Clients Say - matching Figma */}
      <section className="py-16 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="section-title">{t('reviews.title')}</h2>
          <p className="section-subtitle mb-12">
            Real reviews from real clients who found their perfect match
          </p>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            {testimonials.map((testimonial, index) => (
              <div key={index} className="bg-white rounded-2xl p-6 border border-gray-100">
                <div className="text-primary-200 text-4xl font-serif mb-4">"</div>
                <div className="flex gap-1 mb-3">
                  {[...Array(testimonial.rating)].map((_, i) => (
                    <span key={i} className="text-star text-lg">★</span>
                  ))}
                </div>
                <p className="text-text-secondary text-sm mb-6 leading-relaxed">
                  {testimonial.text}
                </p>
                <div className="flex items-center gap-3">
                  <div className="avatar bg-primary-600">
                    {testimonial.initials}
                  </div>
                  <div>
                    <p className="font-medium text-text-primary text-sm">{testimonial.name}</p>
                    <p className="text-text-muted text-xs">{testimonial.event}</p>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Banner - matching Figma blue banner */}
      <section className="py-16">
        <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="hero-gradient rounded-3xl py-12 px-8 text-center text-white">
            <h2 className="text-2xl md:text-3xl font-bold mb-4">
              List Your Service on EventHub
            </h2>
            <p className="text-blue-100 mb-6 max-w-2xl mx-auto">
              Join thousands of professionals growing their business with EventHub. Get discovered by clients looking for your expertise.
            </p>
            <div className="flex flex-wrap justify-center gap-6 mb-8 text-sm">
              <div className="flex items-center gap-2">
                <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                </svg>
                <span>Free to join</span>
              </div>
              <div className="flex items-center gap-2">
                <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                </svg>
                <span>Instant bookings</span>
              </div>
              <div className="flex items-center gap-2">
                <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                </svg>
                <span>{t('home.247Support')}</span>
              </div>
            </div>
            <Link
              to="/register"
              className="inline-flex items-center gap-2 bg-white text-primary-600 hover:bg-gray-50 px-8 py-3 rounded-full font-medium transition-colors"
            >
              {t('home.getStarted')}
              <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
              </svg>
            </Link>
          </div>
        </div>
      </section>
    </div>
  );
};

export default Home;
