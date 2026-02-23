# Service Management Implementation Guide

## Overview
This document outlines the complete implementation of the Service Management system that allows **ONLY Service Providers** to create, manage, and edit their services. Customers can only view public service listings.

---

## 1. DATABASE MODELS

### Service Model
Located in: `backend/apps/services/models.py`

```python
class Service(models.Model):
    """
    Services offered by service providers
    
    IMPORTANT FIELDS:
    - provider (ForeignKey): Links service to the Service Provider who created it
    - category (ForeignKey): Service category (DJ, Singer, Photographer, etc.)
    - title: Service name (e.g., "Wedding DJ Services")
    - status: Publication status (draft, published, inactive)
    - pricing_type: How pricing works (hourly, daily, package, custom)
    - base_price: Base price for the service
    - location, city, state, country: Service location
    - is_active: Whether service is currently available
    - created_at: When service was created
    """
    
    # PROVIDER LINK (REQUIRED)
    provider = models.ForeignKey(User, on_delete=models.CASCADE, related_name='services')
    
    # CATEGORY LINK (REQUIRED)
    category = models.ForeignKey(ServiceCategory, on_delete=models.PROTECT, related_name='services')
    
    # BASIC INFO
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    description = models.TextField()
    
    # PRICING
    PRICING_TYPE_CHOICES = (
        ('hourly', 'Hourly Rate'),
        ('daily', 'Daily Rate'),
        ('package', 'Package Price'),
        ('custom', 'Custom Quote'),
    )
    pricing_type = models.CharField(max_length=10, choices=PRICING_TYPE_CHOICES)
    base_price = models.DecimalField(max_digits=10, decimal_places=2)
    max_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    price_details = models.TextField(blank=True)
    
    # LOCATION
    location = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100)
    service_areas = models.TextField(help_text="Comma-separated list of service areas")
    
    # STATUS
    STATUS_CHOICES = (
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('inactive', 'Inactive'),
    )
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')
    
    # METADATA
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    views_count = models.IntegerField(default=0)
    average_rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    total_reviews = models.IntegerField(default=0)
    total_bookings = models.IntegerField(default=0)
```

### Related Models

**ServiceProviderProfile** (in `backend/apps/users/models.py`)
```python
class ServiceProviderProfile(models.Model):
    """
    Extended profile for service providers
    
    IMPORTANT: service_category field is REQUIRED before a provider can create services
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='provider_profile')
    service_category = models.ForeignKey(
        'services.ServiceCategory',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='providers'
    )
    business_name = models.CharField(max_length=255)
    business_description = models.TextField(blank=True)
    # ... more fields
```

**User Model** (in `backend/apps/users/models.py`)
```python
class User(AbstractUser):
    """
    Custom User model
    
    IMPORTANT: user_type field determines if user is a Service Provider
    """
    USER_TYPE_CHOICES = (
        ('customer', 'Customer'),
        ('provider', 'Service Provider'),
    )
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='customer')
```

---

## 2. PERMISSIONS

### Permission Classes
Located in: `backend/apps/services/permissions.py`

#### IsServiceProvider
Allows ONLY authenticated users registered as Service Providers to perform POST requests.

```python
from apps.services.permissions import IsServiceProvider

# REQUIREMENTS:
# 1. User must be authenticated
# 2. User must have user_type = 'provider'
# 3. User must have ServiceProviderProfile with service_category set
# 4. Service category cannot be None/null

class MyView(generics.CreateAPIView):
    permission_classes = [IsServiceProvider]
```

**Error Responses:**
```json
{
    "detail": "Only Service Providers can perform this action. Please register as a Service Provider."
}
```

#### IsOwnerOrReadOnly
Allows only the owner (provider) to edit/delete their own services.

```python
from apps.services.permissions import IsOwnerOrReadOnly

class ServiceDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsOwnerOrReadOnly]
```

**Error Responses:**
```json
{
    "detail": "You can only modify your own services."
}
```

#### IsServiceProviderOrReadOnly
Combines both - allows public reading but only providers can create.

---

## 3. API ENDPOINTS

### 3.1 Create Service (POST)
**Endpoint:** `POST /api/services/`  
**Permission:** `IsServiceProvider` (authenticated Service Providers only)  
**Description:** Create a new service

**Request Payload:**
```json
{
    "title": "Wedding DJ Services",
    "description": "Professional DJ for wedding events with 15 years of experience",
    "category": 1,
    "event_types": [1, 2],
    "pricing_type": "hourly",
    "base_price": "150.00",
    "max_price": "300.00",
    "price_details": "Additional charges apply for travel outside NYC",
    "location": "Manhattan, New York",
    "city": "New York",
    "state": "NY",
    "country": "USA",
    "service_areas": "Manhattan, Brooklyn, Queens, Bronx",
    "capacity": 500,
    "duration": "4-8 hours",
    "features": "Sound system, lighting, MC services, custom playlist",
    "terms_and_conditions": "50% deposit required to confirm booking",
    "cancellation_policy": "Full refund if cancelled 30 days before event",
    "video_url": "https://youtube.com/watch?v=...",
    "status": "published"
}
```

**Response (201 Created):**
```json
{
    "id": 42,
    "slug": "wedding-dj-services",
    "title": "Wedding DJ Services",
    "description": "Professional DJ for wedding events...",
    "category": 1,
    "event_types": [1, 2],
    "pricing_type": "hourly",
    "base_price": "150.00",
    "max_price": "300.00",
    "location": "Manhattan, New York",
    "city": "New York",
    "state": "NY",
    "country": "USA",
    "status": "published",
    "created_at": "2024-01-20T10:30:00Z"
}
```

**Error Responses:**

1. **Not a Service Provider (403 Forbidden):**
```json
{
    "detail": "Only Service Providers can perform this action. Please register as a Service Provider."
}
```

2. **Missing Service Category (400 Bad Request):**
```json
{
    "detail": "You must set a service category in your profile before creating services. Edit your Service Provider profile to select a category."
}
```

3. **Invalid Category (400 Bad Request):**
```json
{
    "category": ["You can only create services in your primary category: DJ. Edit your profile to change your service category."]
}
```

4. **Invalid Price (400 Bad Request):**
```json
{
    "base_price": ["Base price must be greater than 0."]
}
```

---

### 3.2 List Services (GET)
**Endpoint:** `GET /api/services/`  
**Permission:** `AllowAny` (public)  
**Description:** Get all published services with advanced filters

**Query Parameters:**
```
?status=published              # Filter by status (draft, published, inactive)
?city=New%20York              # Filter by city
?country=USA                  # Filter by country
?pricing_type=hourly          # Filter by pricing type
?category=dj                  # Filter by category slug
?event_type=wedding           # Filter by event type slug
?min_price=100                # Minimum price
?max_price=500                # Maximum price
?min_rating=4.5               # Minimum average rating
?date=2024-02-14              # Filter by available date
?search=DJ                    # Search in title, description, city, service_areas
?ordering=base_price          # Sort (base_price, average_rating, created_at, total_reviews)
```

**Example Requests:**
```bash
# Get all published DJ services in New York under $300
GET /api/services/?category=dj&city=New%20York&max_price=300&status=published

# Get highly-rated services
GET /api/services/?min_rating=4.5&ordering=-average_rating

# Search and filter
GET /api/services/?search=wedding&pricing_type=hourly

# Get available services on specific date
GET /api/services/?date=2024-02-14&status=published
```

**Response (200 OK):**
```json
{
    "count": 15,
    "next": "http://api/services/?page=2",
    "previous": null,
    "results": [
        {
            "id": 1,
            "slug": "wedding-dj-services",
            "title": "Wedding DJ Services",
            "description": "Professional DJ...",
            "category": {
                "id": 1,
                "name": "DJ",
                "slug": "dj"
            },
            "event_types": [
                {
                    "id": 1,
                    "name": "Wedding",
                    "slug": "wedding"
                }
            ],
            "base_price": "150.00",
            "max_price": "300.00",
            "pricing_type": "hourly",
            "city": "New York",
            "state": "NY",
            "country": "USA",
            "featured_image_url": "https://api.example.com/media/services/dj-1.jpg",
            "average_rating": 4.8,
            "total_reviews": 24,
            "provider_name": "John Doe",
            "provider_business_name": "Elite DJ Services",
            "is_featured": true,
            "views_count": 245,
            "created_at": "2024-01-15T10:30:00Z"
        }
    ]
}
```

---

### 3.3 Get Service Details (GET)
**Endpoint:** `GET /api/services/<slug>/`  
**Permission:** `AllowAny` (public)  
**Description:** Get detailed information about a specific service

**Example:**
```bash
GET /api/services/wedding-dj-services/
```

**Response (200 OK):**
```json
{
    "id": 1,
    "slug": "wedding-dj-services",
    "title": "Wedding DJ Services",
    "description": "Professional DJ for wedding events...",
    "category": {
        "id": 1,
        "name": "DJ",
        "slug": "dj",
        "description": "DJ and music entertainment services"
    },
    "event_types": [
        {
            "id": 1,
            "name": "Wedding",
            "slug": "wedding"
        }
    ],
    "pricing_type": "hourly",
    "base_price": "150.00",
    "max_price": "300.00",
    "price_details": "Additional charges for travel",
    "location": "Manhattan, New York",
    "city": "New York",
    "state": "NY",
    "country": "USA",
    "service_areas": "Manhattan, Brooklyn, Queens",
    "capacity": 500,
    "duration": "4-8 hours",
    "features": "Sound system, lighting, MC services",
    "terms_and_conditions": "50% deposit required",
    "cancellation_policy": "Full refund if cancelled 30 days before",
    "featured_image": "https://api.example.com/media/services/dj-1.jpg",
    "video_url": "https://youtube.com/watch?v=...",
    "images": [
        {
            "id": 1,
            "image": "https://api.example.com/media/services/dj-2.jpg",
            "caption": "Setup example",
            "order": 0,
            "created_at": "2024-01-15T10:30:00Z"
        }
    ],
    "status": "published",
    "is_featured": true,
    "views_count": 245,
    "average_rating": 4.8,
    "total_reviews": 24,
    "total_bookings": 12,
    "provider": {
        "id": 5,
        "email": "dj@example.com",
        "first_name": "John",
        "last_name": "Doe"
    },
    "provider_business_name": "Elite DJ Services",
    "provider_profile": {
        "id": 5,
        "user": 5,
        "business_name": "Elite DJ Services",
        "business_description": "We provide premium DJ services...",
        "city": "New York",
        "country": "USA",
        "website": "https://elitedjservices.com"
    },
    "is_favorited": false,
    "created_at": "2024-01-15T10:30:00Z",
    "updated_at": "2024-01-20T14:15:00Z"
}
```

---

### 3.4 Update Service (PUT/PATCH)
**Endpoint:** `PUT /api/services/<slug>/` or `PATCH /api/services/<slug>/`  
**Permission:** `IsOwnerOrReadOnly` (provider owner only)  
**Description:** Update own service

**Request Payload (PUT - all fields):**
```json
{
    "title": "Premium Wedding DJ Services",
    "slug": "wedding-dj-services",
    "description": "Updated description...",
    "category": 1,
    "event_types": [1, 2],
    "pricing_type": "hourly",
    "base_price": "200.00",
    "max_price": "400.00",
    "location": "Manhattan, New York",
    "city": "New York",
    "state": "NY",
    "country": "USA",
    "service_areas": "Manhattan, Brooklyn, Queens, Bronx",
    "status": "published"
}
```

**Request Payload (PATCH - partial):**
```json
{
    "title": "Premium Wedding DJ Services",
    "base_price": "200.00",
    "status": "published"
}
```

**Response (200 OK):**
```json
{
    "id": 1,
    "slug": "wedding-dj-services",
    "title": "Premium Wedding DJ Services",
    "base_price": "200.00",
    "status": "published",
    "updated_at": "2024-01-21T10:30:00Z"
}
```

**Error Responses:**

1. **Not the Owner (403 Forbidden):**
```json
{
    "detail": "You don't have permission to modify this service. Only the service owner can make changes."
}
```

2. **Service Not Found (404 Not Found):**
```json
{
    "detail": "Not found."
}
```

---

### 3.5 Delete Service (DELETE)
**Endpoint:** `DELETE /api/services/<slug>/`  
**Permission:** `IsOwnerOrReadOnly` (provider owner only)  
**Description:** Delete own service

**Request:**
```bash
DELETE /api/services/wedding-dj-services/
```

**Response (204 No Content):**
```
No content returned
```

**Error Responses:**

1. **Not the Owner (403 Forbidden):**
```json
{
    "detail": "You don't have permission to modify this service. Only the service owner can make changes."
}
```

---

### 3.6 My Services (GET)
**Endpoint:** `GET /api/services/my-services/`  
**Permission:** `IsServiceProvider` (authenticated Service Providers only)  
**Description:** Get all services created by the logged-in provider (includes drafts, published, inactive)

**Response (200 OK):**
```json
{
    "count": 5,
    "next": null,
    "previous": null,
    "results": [
        {
            "id": 1,
            "slug": "wedding-dj-services",
            "title": "Wedding DJ Services",
            "category": {...},
            "base_price": "150.00",
            "max_price": "300.00",
            "pricing_type": "hourly",
            "city": "New York",
            "state": "NY",
            "country": "USA",
            "featured_image_url": "https://api.example.com/media/services/dj-1.jpg",
            "average_rating": 4.8,
            "total_reviews": 24,
            "provider_name": "John Doe",
            "provider_business_name": "Elite DJ Services",
            "is_featured": true,
            "views_count": 245,
            "status": "published",
            "created_at": "2024-01-15T10:30:00Z"
        },
        {
            "id": 2,
            "slug": "corporate-events-dj",
            "title": "Corporate Events DJ",
            "status": "draft",
            "created_at": "2024-01-20T10:30:00Z"
        }
    ]
}
```

**Error Responses:**

1. **Not a Service Provider (403 Forbidden):**
```json
{
    "detail": "Only Service Providers can perform this action."
}
```

---

## 4. SERIALIZERS

### ServiceCreateUpdateSerializer
Located in: `backend/apps/services/serializers.py`

Used for POST (create) and PUT/PATCH (update) operations.

**Key Features:**
- Auto-generates slug from title
- Validates provider has service_category set
- Validates category matches provider's primary category
- Validates prices are positive
- Automatically sets provider from authenticated user
- Handles image uploads

**Validation Logic:**
```python
def validate(self, data):
    request = self.context.get('request')
    
    # Check provider has profile
    if not hasattr(request.user, 'provider_profile'):
        raise ValidationError("Must have Service Provider profile")
    
    # Check provider has service category
    provider_profile = request.user.provider_profile
    if not provider_profile.service_category:
        raise ValidationError("Must set service category in profile")
    
    return data
```

---

## 5. COMPLETE WORKFLOW EXAMPLES

### Example 1: Register as Service Provider & Create Service

**Step 1: User registers with user_type='provider'**
```bash
POST /api/auth/register/
{
    "email": "dj@example.com",
    "password": "SecurePass123",
    "first_name": "John",
    "last_name": "Doe",
    "user_type": "provider"
}
```

**Step 2: Create ServiceProviderProfile with service_category**
```bash
POST /api/providers/profile/
{
    "business_name": "Elite DJ Services",
    "business_description": "Premium DJ services for events",
    "service_category": 1,  # Must select a category (DJ, Singer, Photographer, etc.)
    "city": "New York",
    "country": "USA",
    "service_areas": "Manhattan, Brooklyn, Queens"
}
```

**Step 3: Provider can now create services**
```bash
POST /api/services/
{
    "title": "Wedding DJ Services",
    "description": "Professional DJ for weddings",
    "category": 1,
    "event_types": [1, 2],
    "pricing_type": "hourly",
    "base_price": "150.00",
    "city": "New York",
    "state": "NY",
    "country": "USA",
    "service_areas": "Manhattan, Brooklyn",
    "status": "published"
}
```

**Step 4: Service appears in public listings**
```bash
GET /api/services/?category=dj&city=New%20York
# Returns the newly created service
```

### Example 2: Customer Views Services

**Step 1: Customer (no auth required) views services**
```bash
GET /api/services/?category=dj&city=New%20York
# Returns all published DJ services in New York
```

**Step 2: Customer views service details**
```bash
GET /api/services/wedding-dj-services/
# Returns full service details including provider info
```

**Step 3: Customer tries to create service (FAILS)**
```bash
POST /api/services/
{
    "title": "My Service",
    ...
}

# Response (403 Forbidden):
{
    "detail": "Only Service Providers can perform this action."
}
```

### Example 3: Provider Manages Their Services

**Step 1: Provider views their services**
```bash
GET /api/services/my-services/
# Returns all provider's services (draft, published, inactive)
```

**Step 2: Provider updates their service**
```bash
PATCH /api/services/wedding-dj-services/
{
    "base_price": "200.00",
    "status": "published"
}
```

**Step 3: Provider deletes their service**
```bash
DELETE /api/services/wedding-dj-services/
# Returns 204 No Content
```

---

## 6. FRONTEND INTEGRATION

### Conditional Rendering - Show "Add Service" Button Only for Providers

```jsx
import { useContext } from 'react';
import { AuthContext } from './contexts/AuthContext';

function ServiceButtons() {
    const { user } = useContext(AuthContext);

    // ONLY show "Add Service" button for providers
    if (user?.user_type !== 'provider') {
        return null;
    }

    return (
        <button onClick={() => navigate('/services/new')}>
            + Add New Service
        </button>
    );
}
```

### Service Form Component

```jsx
import { useContext, useState } from 'react';
import { AuthContext } from './contexts/AuthContext';
import { API } from './services/api';

function ServiceForm({ serviceId = null }) {
    const { user, token } = useContext(AuthContext);
    const [formData, setFormData] = useState({
        title: '',
        description: '',
        category: '',
        event_types: [],
        pricing_type: 'hourly',
        base_price: '',
        city: '',
        state: '',
        country: '',
        service_areas: '',
        status: 'draft'
    });
    const [error, setError] = useState('');
    const [loading, setLoading] = useState(false);

    // Check if user is a provider
    if (user?.user_type !== 'provider') {
        return <div className="alert alert-danger">Only service providers can manage services.</div>;
    }

    const handleChange = (e) => {
        const { name, value } = e.target;
        setFormData(prev => ({ ...prev, [name]: value }));
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        setError('');

        try {
            const url = serviceId 
                ? `/api/services/${serviceId}/`
                : '/api/services/';
            
            const method = serviceId ? 'PUT' : 'POST';

            const response = await API.request({
                method,
                url,
                data: formData,
                headers: { Authorization: `Bearer ${token}` }
            });

            // Redirect to My Services page
            navigate('/services/my-services');
        } catch (err) {
            setError(err.response?.data?.detail || 'Failed to save service');
        } finally {
            setLoading(false);
        }
    };

    return (
        <form onSubmit={handleSubmit}>
            {error && <div className="alert alert-danger">{error}</div>}
            
            <div className="form-group">
                <label>Service Title *</label>
                <input
                    type="text"
                    name="title"
                    value={formData.title}
                    onChange={handleChange}
                    placeholder="e.g., Wedding DJ Services"
                    required
                />
            </div>

            <div className="form-group">
                <label>Description *</label>
                <textarea
                    name="description"
                    value={formData.description}
                    onChange={handleChange}
                    placeholder="Detailed service description"
                    required
                />
            </div>

            <div className="form-row">
                <div className="form-group">
                    <label>Base Price *</label>
                    <input
                        type="number"
                        name="base_price"
                        value={formData.base_price}
                        onChange={handleChange}
                        placeholder="150.00"
                        step="0.01"
                        required
                    />
                </div>

                <div className="form-group">
                    <label>Pricing Type *</label>
                    <select
                        name="pricing_type"
                        value={formData.pricing_type}
                        onChange={handleChange}
                    >
                        <option value="hourly">Hourly</option>
                        <option value="daily">Daily</option>
                        <option value="package">Package</option>
                        <option value="custom">Custom Quote</option>
                    </select>
                </div>
            </div>

            <div className="form-row">
                <div className="form-group">
                    <label>City *</label>
                    <input
                        type="text"
                        name="city"
                        value={formData.city}
                        onChange={handleChange}
                        required
                    />
                </div>

                <div className="form-group">
                    <label>State</label>
                    <input
                        type="text"
                        name="state"
                        value={formData.state}
                        onChange={handleChange}
                    />
                </div>

                <div className="form-group">
                    <label>Country *</label>
                    <input
                        type="text"
                        name="country"
                        value={formData.country}
                        onChange={handleChange}
                        required
                    />
                </div>
            </div>

            <div className="form-group">
                <label>Status</label>
                <select
                    name="status"
                    value={formData.status}
                    onChange={handleChange}
                >
                    <option value="draft">Draft (Hidden from public)</option>
                    <option value="published">Published (Visible to customers)</option>
                    <option value="inactive">Inactive (No longer available)</option>
                </select>
            </div>

            <button type="submit" disabled={loading} className="btn btn-primary">
                {loading ? 'Saving...' : (serviceId ? 'Update Service' : 'Create Service')}
            </button>
        </form>
    );
}

export default ServiceForm;
```

### My Services Page

```jsx
import { useContext, useEffect, useState } from 'react';
import { AuthContext } from './contexts/AuthContext';
import { API } from './services/api';
import { useNavigate } from 'react-router-dom';

function MyServices() {
    const { user, token } = useContext(AuthContext);
    const navigate = useNavigate();
    const [services, setServices] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState('');

    useEffect(() => {
        fetchServices();
    }, []);

    const fetchServices = async () => {
        try {
            const response = await API.request({
                url: '/api/services/my-services/',
                headers: { Authorization: `Bearer ${token}` }
            });
            setServices(response.data.results || []);
        } catch (err) {
            setError('Failed to load your services');
        } finally {
            setLoading(false);
        }
    };

    const handleDelete = async (slug) => {
        if (!window.confirm('Are you sure you want to delete this service?')) return;

        try {
            await API.request({
                method: 'DELETE',
                url: `/api/services/${slug}/`,
                headers: { Authorization: `Bearer ${token}` }
            });
            setServices(services.filter(s => s.slug !== slug));
        } catch (err) {
            alert('Failed to delete service');
        }
    };

    if (!user || user.user_type !== 'provider') {
        return <div className="alert alert-danger">Only service providers can access this page.</div>;
    }

    if (loading) return <div>Loading...</div>;
    if (error) return <div className="alert alert-danger">{error}</div>;

    return (
        <div className="my-services-page">
            <div className="page-header">
                <h1>My Services</h1>
                <button onClick={() => navigate('/services/new')} className="btn btn-primary">
                    + Add New Service
                </button>
            </div>

            {services.length === 0 ? (
                <div className="empty-state">
                    <p>You haven't created any services yet.</p>
                    <button onClick={() => navigate('/services/new')} className="btn btn-primary">
                        Create Your First Service
                    </button>
                </div>
            ) : (
                <div className="services-table">
                    <table>
                        <thead>
                            <tr>
                                <th>Service Name</th>
                                <th>Category</th>
                                <th>Price</th>
                                <th>Status</th>
                                <th>Created</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody>
                            {services.map(service => (
                                <tr key={service.id}>
                                    <td>{service.title}</td>
                                    <td>{service.category.name}</td>
                                    <td>${service.base_price}</td>
                                    <td>
                                        <span className={`status-badge status-${service.status}`}>
                                            {service.status}
                                        </span>
                                    </td>
                                    <td>{new Date(service.created_at).toLocaleDateString()}</td>
                                    <td>
                                        <button
                                            onClick={() => navigate(`/services/${service.slug}/edit`)}
                                            className="btn btn-sm btn-secondary"
                                        >
                                            Edit
                                        </button>
                                        <button
                                            onClick={() => handleDelete(service.slug)}
                                            className="btn btn-sm btn-danger"
                                        >
                                            Delete
                                        </button>
                                    </td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                </div>
            )}
        </div>
    );
}

export default MyServices;
```

---

## 7. BUSINESS LOGIC RULES

### Service Creation Rules
1. **Provider Requirement:** Only users with `user_type='provider'` can create services
2. **Profile Requirement:** Provider must have a `ServiceProviderProfile` instance
3. **Category Requirement:** Provider's profile must have a `service_category` set
4. **Ownership:** Service is automatically linked to the authenticated provider
5. **Slug Generation:** Slug is auto-generated from title if not provided
6. **Status:** Default status is 'draft' (hidden from public)

### Service Visibility Rules
1. **Public Listing:** `/api/services/` shows ONLY published services
2. **Provider's Services:** `/api/services/my-services/` shows ALL services (draft, published, inactive)
3. **Detail View:** Public can view published services; providers can view their own

### Permission Rules
1. **Create:** ONLY Service Providers (IsServiceProvider)
2. **Read:** Anyone can read published services (AllowAny)
3. **Update:** ONLY service owner (IsOwnerOrReadOnly)
4. **Delete:** ONLY service owner (IsOwnerOrReadOnly)

---

## 8. ERROR HANDLING

### Common Error Scenarios

**1. User is not a Service Provider**
```
Status: 403 Forbidden
{
    "detail": "Only Service Providers can perform this action. Please register as a Service Provider."
}
```

**2. Provider missing service category**
```
Status: 400 Bad Request
{
    "detail": "You must set a service category in your profile before creating services."
}
```

**3. Trying to modify someone else's service**
```
Status: 403 Forbidden
{
    "detail": "You don't have permission to modify this service. Only the service owner can make changes."
}
```

**4. Invalid price**
```
Status: 400 Bad Request
{
    "base_price": ["Base price must be greater than 0."]
}
```

**5. Service not found**
```
Status: 404 Not Found
{
    "detail": "Not found."
}
```

---

## 9. URL CONFIGURATION

Update `backend/apps/services/urls.py`:

```python
from django.urls import path
from .views import (
    EventTypeListView, ServiceCategoryListView, ServiceListCreateView,
    ServiceDetailView, MyServicesView, ServiceAvailabilityView,
    FavoriteListCreateView, FavoriteDeleteView, toggle_favorite
)

urlpatterns = [
    # Public endpoints
    path('event-types/', EventTypeListView.as_view(), name='event_types'),
    path('categories/', ServiceCategoryListView.as_view(), name='categories'),
    path('', ServiceListCreateView.as_view(), name='service_list_create'),
    path('<slug:slug>/', ServiceDetailView.as_view(), name='service_detail'),
    
    # Provider-only endpoints
    path('my-services/', MyServicesView.as_view(), name='my_services'),
    
    # Availability and favorites
    path('<int:service_id>/availability/', ServiceAvailabilityView.as_view(), name='service_availability'),
    path('<int:service_id>/toggle-favorite/', toggle_favorite, name='toggle_favorite'),
    path('favorites/', FavoriteListCreateView.as_view(), name='favorites'),
    path('favorites/<int:pk>/', FavoriteDeleteView.as_view(), name='favorite_delete'),
]
```

---

## 10. DATABASE QUERIES & OPTIMIZATION

### Optimized Queries

```python
# ServiceListCreateView - optimized for public listing
queryset = Service.objects.filter(
    status='published'
).select_related(
    'category', 'provider'
).prefetch_related(
    'event_types', 'images'
)

# MyServicesView - optimized for provider's own services
queryset = Service.objects.filter(
    provider=self.request.user
).select_related(
    'category', 'provider'
).prefetch_related(
    'event_types', 'images'
)
```

These queries use:
- `select_related()` for ForeignKey relationships (1:1) to avoid N+1 queries
- `prefetch_related()` for ManyToMany relationships to batch load related objects

---

## 11. MIGRATION & DEPLOYMENT

### No New Migrations Needed
The Service model already exists. If you added the `permissions.py` file, no database migrations are required.

### Required Files Updated
1. ✅ `backend/apps/services/permissions.py` (NEW)
2. ✅ `backend/apps/services/serializers.py` (UPDATED)
3. ✅ `backend/apps/services/views.py` (UPDATED)

### Testing the Implementation

```bash
# 1. Start backend
cd backend
python manage.py runserver

# 2. Test as customer (should fail)
curl -X POST http://localhost:8000/api/services/ \
    -H "Authorization: Bearer CUSTOMER_TOKEN" \
    -d "title=Test"
# Response: 403 Forbidden

# 3. Test as provider (should succeed)
curl -X POST http://localhost:8000/api/services/ \
    -H "Authorization: Bearer PROVIDER_TOKEN" \
    -d "title=Wedding DJ" \
    -d "category=1" \
    -d "base_price=150"
# Response: 201 Created

# 4. Test public listing
curl http://localhost:8000/api/services/
# Response: 200 OK with published services
```

---

## Summary

This implementation ensures:

✅ **ONLY Service Providers can create services**
✅ **Providers manage only their own services**
✅ **Customers can only view public services**
✅ **Service categories are required before creating services**
✅ **Automatic provider linking and slug generation**
✅ **Comprehensive permission checking**
✅ **Frontend conditional rendering for provider features**
✅ **Backward-compatible with existing registration flow**
✅ **No UI design changes required**

All business logic, permissions, and API endpoints are fully documented above.
