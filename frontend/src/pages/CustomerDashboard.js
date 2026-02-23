import React from 'react';
import { useAuth } from '../contexts/AuthContext';

const CustomerDashboard = () => {
  const { user } = useAuth();

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <h1 className="text-3xl font-bold mb-8">Welcome, {user?.first_name}!</h1>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <div className="card">
          <h3 className="text-lg font-semibold mb-2">Upcoming Bookings</h3>
          <p className="text-3xl font-bold text-primary-600">0</p>
        </div>
        <div className="card">
          <h3 className="text-lg font-semibold mb-2">Past Events</h3>
          <p className="text-3xl font-bold text-primary-600">0</p>
        </div>
        <div className="card">
          <h3 className="text-lg font-semibold mb-2">Favorites</h3>
          <p className="text-3xl font-bold text-primary-600">0</p>
        </div>
      </div>

      <div className="card">
        <h2 className="text-2xl font-bold mb-4">Your Events</h2>
        <p className="text-gray-600">Events list - to be implemented</p>
      </div>
    </div>
  );
};

export default CustomerDashboard;
