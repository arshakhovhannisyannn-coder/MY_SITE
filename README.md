# Event Management and Resource Booking Platform

A full-stack web application for discovering, comparing, and booking service providers for various events (weddings, birthdays, corporate events, conferences).

## Technology Stack

### Backend
- **Framework**: Django 5.0.1 with Django REST Framework
- **Database**: MySQL
- **Authentication**: JWT (djangorestframework-simplejwt)
- **File Storage**: Django media files (with Cloudinary integration support)

### Frontend
- **Framework**: React 18+
- **Routing**: React Router v6
- **Styling**: Tailwind CSS
- **State Management**: React Context API
- **Form Handling**: React Hook Form
- **HTTP Client**: Axios

## Features

### User Management
- Two user types: Customers and Service Providers
- Registration with email verification
- JWT-based authentication
- Password reset functionality
- Role-based access control
- User profile management

### Service Management
- Service categories: Venues, Catering, Photography, DJ, Decoration, etc.
- Event types: Weddings, Birthdays, Corporate Events, Conferences
- Service listings with detailed information
- Image gallery for each service
- Pricing structures (hourly, daily, package, custom)
- Availability calendar management
- Search and filter functionality
- Service comparison tool

### Booking System
- Multi-service cart for events
- Event creation and management
- Booking request workflow (pending → confirmed/declined)
- Calendar integration
- Availability checking
- Booking status tracking
- Cancellation management

### Reviews and Ratings
- 5-star rating system with detailed criteria
- Written reviews with optional photos
- Only verified bookings can leave reviews
- Provider response to reviews
- Helpful/unhelpful voting
- Review moderation

### Messaging System
- In-app messaging between customers and providers
- Thread-based conversations
- Message notifications
- Read/unread status
- Service inquiry system

### Notifications
- Email notifications
- In-app notification center
- Notification preferences management
- Real-time updates for bookings, messages, reviews

### Dashboards
**Customer Dashboard**:
- Upcoming events and bookings
- Past bookings history
- Favorites/wishlist
- Reviews to write
- Messages inbox

**Service Provider Dashboard**:
- Booking requests
- Confirmed bookings calendar
- Service listings management
- Availability calendar
- Reviews received
- Analytics (views, bookings, revenue)

## Project Structure

```
event-management/
├── backend/
│   ├── manage.py
│   ├── config/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── apps/
│   │   ├── users/          # User authentication and profiles
│   │   ├── services/       # Service listings and categories
│   │   ├── bookings/       # Booking management
│   │   ├── reviews/        # Reviews and ratings
│   │   ├── messaging/      # In-app messaging
│   │   └── notifications/  # Notification system
│   ├── media/
│   ├── static/
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   │   ├── common/
│   │   │   ├── auth/
│   │   │   ├── services/
│   │   │   ├── bookings/
│   │   │   ├── reviews/
│   │   │   └── dashboard/
│   │   ├── pages/
│   │   ├── contexts/
│   │   ├── hooks/
│   │   ├── services/
│   │   ├── utils/
│   │   ├── App.js
│   │   └── index.js
│   ├── package.json
│   └── tailwind.config.js
└── README.md
```

## Installation

### Prerequisites
- Python 3.8+
- Node.js 16+
- MySQL 8.0+
- Git

### Backend Setup

1. **Clone the repository**
```bash
git clone <repository-url>
cd event-management
```

2. **Create virtual environment**
```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Create MySQL database**
```sql
CREATE DATABASE event_management CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

5. **Configure environment variables**
```bash
cp .env.example .env
# Edit .env with your database credentials and other settings
```

6. **Run migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

7. **Create superuser**
```bash
python manage.py createsuperuser
```

8. **Load seed data (optional)**
```bash
python manage.py loaddata seed_data.json
```

9. **Run development server**
```bash
python manage.py runserver
```

Backend will be available at: `http://localhost:8000`
Admin panel: `http://localhost:8000/admin`

### Frontend Setup

1. **Navigate to frontend directory**
```bash
cd ../frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Configure environment variables**
```bash
cp .env.example .env
# Edit .env with your API URL
```

4. **Run development server**
```bash
npm start
```

Frontend will be available at: `http://localhost:3000`

## API Endpoints

### Authentication
```
POST   /api/auth/register/              # Register new user
POST   /api/auth/login/                 # Login
POST   /api/auth/logout/                # Logout
POST   /api/auth/token/refresh/         # Refresh JWT token
GET    /api/auth/me/                    # Get current user
POST   /api/auth/password-reset/        # Request password reset
POST   /api/auth/password-reset/confirm/ # Confirm password reset
POST   /api/auth/change-password/       # Change password
```

### User Profiles
```
GET    /api/auth/profile/               # Get user profile
PUT    /api/auth/profile/               # Update user profile
GET    /api/auth/provider-profile/      # Get provider profile
PUT    /api/auth/provider-profile/      # Update provider profile
```

### Services
```
GET    /api/services/                   # List services (with filters)
POST   /api/services/                   # Create service (provider only)
GET    /api/services/{slug}/            # Get service details
PUT    /api/services/{slug}/            # Update service (owner only)
DELETE /api/services/{slug}/            # Delete service (owner only)
GET    /api/services/my-services/       # Get provider's services
GET    /api/services/categories/        # List service categories
GET    /api/services/event-types/       # List event types
GET    /api/services/{id}/availability/ # Get service availability
POST   /api/services/{id}/availability/ # Set availability (owner)
POST   /api/services/{id}/toggle-favorite/ # Toggle favorite
```

### Bookings
```
GET    /api/bookings/                   # List bookings
POST   /api/bookings/                   # Create booking
GET    /api/bookings/{id}/              # Get booking details
PUT    /api/bookings/{id}/              # Update booking
DELETE /api/bookings/{id}/              # Delete booking
POST   /api/bookings/{id}/status/       # Update booking status
GET    /api/bookings/customer/          # Customer's bookings
GET    /api/bookings/provider/          # Provider's bookings
GET    /api/bookings/events/            # List user's events
POST   /api/bookings/events/            # Create event
GET    /api/bookings/events/{id}/       # Get event details
PUT    /api/bookings/events/{id}/       # Update event
DELETE /api/bookings/events/{id}/       # Delete event
```

### Reviews
```
GET    /api/reviews/                    # List reviews (filter by service)
POST   /api/reviews/                    # Create review
GET    /api/reviews/{id}/               # Get review details
PUT    /api/reviews/{id}/               # Update review (author only)
DELETE /api/reviews/{id}/               # Delete review (author only)
GET    /api/reviews/my-reviews/         # User's reviews
GET    /api/reviews/service/{id}/       # Reviews for a service
POST   /api/reviews/{id}/response/      # Provider response
POST   /api/reviews/{id}/helpful/       # Mark helpful/unhelpful
```

### Messages
```
GET    /api/messages/conversations/     # List conversations
GET    /api/messages/conversations/{id}/ # Get conversation details
POST   /api/messages/                   # Send message
GET    /api/messages/unread-count/      # Get unread message count
POST   /api/messages/conversations/{id}/mark-read/ # Mark as read
```

### Notifications
```
GET    /api/notifications/              # List notifications
GET    /api/notifications/unread-count/ # Get unread count
POST   /api/notifications/{id}/mark-read/ # Mark notification as read
POST   /api/notifications/mark-all-read/ # Mark all as read
GET    /api/notifications/preferences/  # Get notification preferences
PUT    /api/notifications/preferences/  # Update preferences
```

### Favorites
```
GET    /api/services/favorites/         # List user's favorites
POST   /api/services/favorites/         # Add to favorites
DELETE /api/services/favorites/{id}/    # Remove from favorites
```

## Database Schema

### Core Models

**User**
- Extended Django User with user_type (customer/provider)
- Email-based authentication
- Phone, verification status

**UserProfile**
- One-to-one with User
- Bio, location, avatar, date_of_birth

**ServiceProviderProfile**
- One-to-one with User (providers only)
- Business information, logo, ratings
- Social media links
- Verification status

**EventType**
- Weddings, Birthdays, Corporate Events, etc.

**ServiceCategory**
- Venues, Catering, Photography, DJ, etc.

**Service**
- Service listings by providers
- Pricing, location, features
- Availability calendar
- Ratings and statistics

**Event**
- Customer's events
- Event details, location, guest count

**Booking**
- Links Event to Service
- Status workflow (pending → confirmed/declined → completed)
- Pricing, special requests

**Review**
- 5-star rating with detailed criteria
- Written review with optional images
- Provider response

**Conversation & Message**
- In-app messaging
- Thread-based conversations

**Notification**
- System notifications
- Email and in-app

## Development

### Running Tests
```bash
# Backend
cd backend
python manage.py test

# Frontend
cd frontend
npm test
```

### Code Style
- Backend: Follow PEP 8
- Frontend: ESLint with React configuration

### Creating Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Creating Seed Data
```bash
python manage.py create_seed_data
```

## Deployment

### Production Checklist

**Backend**:
1. Set `DEBUG=False` in settings
2. Configure allowed hosts
3. Set up proper SECRET_KEY
4. Configure production database
5. Set up static file serving
6. Configure email settings
7. Set up SSL/HTTPS
8. Enable CORS for frontend domain
9. Set up media file storage (Cloudinary recommended)

**Frontend**:
1. Build production bundle: `npm run build`
2. Configure production API URL
3. Deploy to hosting service (Netlify, Vercel, etc.)
4. Set up environment variables

## Security Features

- JWT authentication with refresh tokens
- Password hashing (Django's default)
- CSRF protection
- SQL injection prevention (Django ORM)
- XSS protection
- Input validation and sanitization
- File upload restrictions
- Rate limiting (recommended to add)

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.

## Support

For support, email support@eventmanagement.com or open an issue in the repository.

## Acknowledgments

- Django and Django REST Framework
- React and React community
- Tailwind CSS
- All open-source contributors
