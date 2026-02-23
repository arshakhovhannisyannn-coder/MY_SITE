import api from './api';

const servicesService = {
  // Get all services with optional filters
  getServices: async (params = {}) => {
    try {
      const response = await api.get('/services/', { params });
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Get single service by slug
  getServiceBySlug: async (slug) => {
    try {
      const response = await api.get(`/services/${slug}/`);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Get service categories
  getCategories: async () => {
    try {
      const response = await api.get('/services/categories/');
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Get event types
  getEventTypes: async () => {
    try {
      const response = await api.get('/services/event-types/');
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Get user's services (provider only)
  getMyServices: async () => {
    try {
      const response = await api.get('/services/my-services/');
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Create new service (provider only)
  createService: async (serviceData) => {
    try {
      const response = await api.post('/services/', serviceData);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Update service (owner only)
  updateService: async (slug, serviceData) => {
    try {
      const response = await api.put(`/services/${slug}/`, serviceData);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Delete service (owner only)
  deleteService: async (slug) => {
    try {
      const response = await api.delete(`/services/${slug}/`);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Toggle favorite
  toggleFavorite: async (serviceId) => {
    try {
      const response = await api.post(`/services/${serviceId}/toggle-favorite/`);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Get favorites
  getFavorites: async () => {
    try {
      const response = await api.get('/favorites/');
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Get service availability
  getAvailability: async (serviceId, params = {}) => {
    try {
      const response = await api.get(`/services/${serviceId}/availability/`, { params });
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Set service availability (owner only)
  setAvailability: async (serviceId, availabilityData) => {
    try {
      const response = await api.post(`/services/${serviceId}/availability/`, availabilityData);
      return response.data;
    } catch (error) {
      throw error;
    }
  }
};

export default servicesService;
