# Service Management - Quick Setup & Testing Guide

## ✅ Implementation Complete

All files have been updated to enforce the **Service Provider Only** model for service management.

### Files Modified/Created

1. **✅ NEW:** `backend/apps/services/permissions.py`
   - `IsServiceProvider` - Only authenticated providers can create services
   - `IsOwnerOrReadOnly` - Only service owners can edit/delete
   - `IsServiceProviderOrReadOnly` - Hybrid permission

2. **✅ UPDATED:** `backend/apps/services/serializers.py`
   - Enhanced `ServiceCreateUpdateSerializer` with validation
   - Checks provider has service_category set
   - Auto-generates slugs
   - Provider auto-linking

3. **✅ UPDATED:** `backend/apps/services/views.py`
   - Applied new permissions to all endpoints
   - Enhanced documentation
   - Optimized querysets

---

## Quick Testing

### 1. Test as CUSTOMER (Should FAIL)

```bash
# Login as customer
POST /api/auth/login/
{
    "email": "customer@example.com",
    "password": "password123"
}

# Try to create service (will fail with 403)
POST /api/services/
Authorization: Bearer <CUSTOMER_TOKEN>
{
    "title": "My Service",
    "category": 1,
    "base_price": "100.00",
    ...
}

# Expected Response (403 Forbidden):
{
    "detail": "Only Service Providers can perform this action. Please register as a Service Provider."
}
```

### 2. Test as SERVICE PROVIDER (Should SUCCEED)

```bash
# Ensure provider has:
# 1. user_type = 'provider'
# 2. ServiceProviderProfile with service_category set

# Create service
POST /api/services/
Authorization: Bearer <PROVIDER_TOKEN>
{
    "title": "Wedding DJ Services",
    "description": "Professional DJ services",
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

# Expected Response (201 Created):
{
    "id": 42,
    "slug": "wedding-dj-services",
    "title": "Wedding DJ Services",
    ...
}
```

### 3. Test My Services Endpoint

```bash
# Get provider's all services (draft, published, inactive)
GET /api/services/my-services/
Authorization: Bearer <PROVIDER_TOKEN>

# Expected Response (200 OK):
{
    "count": 3,
    "results": [
        {
            "id": 42,
            "slug": "wedding-dj-services",
            "title": "Wedding DJ Services",
            "status": "published",
            ...
        },
        ...
    ]
}
```

### 4. Test Public Service Listing

```bash
# Anyone can view (no auth required)
GET /api/services/?category=dj&city=New%20York

# Only shows PUBLISHED services
# Expected Response (200 OK):
{
    "count": 5,
    "results": [...]
}
```

### 5. Test Update Service

```bash
# Only provider who owns the service can update
PUT /api/services/wedding-dj-services/
Authorization: Bearer <PROVIDER_TOKEN>
{
    "title": "Premium Wedding DJ Services",
    "base_price": "200.00"
}

# Expected Response (200 OK):
{
    "id": 42,
    "title": "Premium Wedding DJ Services",
    ...
}

# If different provider tries to update:
# Expected Response (403 Forbidden):
{
    "detail": "You don't have permission to modify this service. Only the service owner can make changes."
}
```

### 6. Test Delete Service

```bash
# Only provider who owns the service can delete
DELETE /api/services/wedding-dj-services/
Authorization: Bearer <PROVIDER_TOKEN>

# Expected Response (204 No Content):
```

---

## Frontend Integration Points

### 1. Show "Add Service" Button ONLY for Providers

```jsx
// In any service-related component
const { user } = useContext(AuthContext);

if (user?.user_type === 'provider') {
    return <button onClick={() => navigate('/services/new')}>+ Add Service</button>;
}
```

### 2. Add Service Form Page

```jsx
// Create `/services/new` route
// Create `/services/:slug/edit` route
// Use the ServiceCreateUpdateSerializer fields as form inputs
```

### 3. My Services Management Page

```jsx
// Create `/services/my-services` route
// Calls GET /api/services/my-services/
// Shows all provider's services (draft + published)
// Allows edit/delete operations
```

---

## Database Validation

### Check if Service Provider Profile has category

```python
# Django shell
python manage.py shell

from apps.users.models import User

provider = User.objects.get(user_type='provider').first()
print(provider.provider_profile.service_category)  # Should NOT be None
```

### If category is None, update it

```python
from apps.services.models import ServiceCategory

provider.provider_profile.service_category = ServiceCategory.objects.first()
provider.provider_profile.save()
```

---

## API Request/Response Examples

### Create Service - Full Example

**Request:**
```http
POST /api/services/ HTTP/1.1
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc...
Content-Type: application/json

{
    "title": "Wedding DJ Services",
    "description": "Professional DJ for weddings with 15 years of experience. We provide high-quality sound systems, lighting, and MC services.",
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
    "status": "published"
}
```

**Response (201 Created):**
```json
{
    "id": 42,
    "slug": "wedding-dj-services",
    "title": "Wedding DJ Services",
    "description": "Professional DJ for weddings...",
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

---

## Permissions Summary

| Endpoint | Method | Permission | Customers | Providers |
|----------|--------|-----------|-----------|-----------|
| /api/services/ | GET | AllowAny | ✅ Can view | ✅ Can view |
| /api/services/ | POST | IsServiceProvider | ❌ BLOCKED | ✅ Can create |
| /api/services/<slug>/ | GET | AllowAny | ✅ Can view | ✅ Can view |
| /api/services/<slug>/ | PUT/PATCH | IsOwnerOrReadOnly | ❌ BLOCKED | ✅ Own only |
| /api/services/<slug>/ | DELETE | IsOwnerOrReadOnly | ❌ BLOCKED | ✅ Own only |
| /api/services/my-services/ | GET | IsServiceProvider | ❌ BLOCKED | ✅ Can view |

---

## What's NOT Changed

✅ Existing registration flow - providers still register with `user_type='provider'`  
✅ UI design - no UI changes required  
✅ Existing endpoints - all working as before  
✅ Database schema - no new migrations needed  
✅ Customer user experience  

---

## Troubleshooting

### Provider gets "Only Service Providers can perform this action"

**Cause:** Provider's `user_type` is not set to 'provider' or `ServiceProviderProfile` doesn't exist

**Fix:**
```python
user.user_type = 'provider'
user.save()
```

### Provider gets "You must set a service category in your profile"

**Cause:** `ServiceProviderProfile.service_category` is None

**Fix:**
```python
from apps.services.models import ServiceCategory
provider = user.provider_profile
provider.service_category = ServiceCategory.objects.first()  # Select appropriate category
provider.save()
```

### Service doesn't appear in public listing

**Cause:** Service status is not 'published'

**Fix:** When creating/updating service, ensure `"status": "published"`

---

## Next Steps

1. **Test the implementation** using the examples above
2. **Update frontend** to add service creation form and My Services page
3. **Add conditional rendering** to show "Add Service" only for providers
4. **Configure your frontend routes** for service management
5. **Deploy to production** when ready

For complete documentation, see: `SERVICE_MANAGEMENT_GUIDE.md`
