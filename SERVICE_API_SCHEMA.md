# Service Management - API Schema & Examples

## Service Model Schema

```json
{
    "id": 42,
    "slug": "wedding-dj-services",
    "title": "Wedding DJ Services",
    "description": "Professional DJ for wedding events with 15 years of experience",
    "category": {
        "id": 1,
        "name": "DJ",
        "slug": "dj",
        "description": "DJ and music entertainment services",
        "image": "https://api.example.com/media/category_images/dj.jpg",
        "is_active": true
    },
    "event_types": [
        {
            "id": 1,
            "name": "Wedding",
            "slug": "wedding",
            "description": "Wedding ceremonies and receptions",
            "is_active": true
        },
        {
            "id": 2,
            "name": "Birthday Party",
            "slug": "birthday-party",
            "description": "Birthday celebrations",
            "is_active": true
        }
    ],
    "pricing_type": "hourly",
    "base_price": "150.00",
    "max_price": "300.00",
    "price_details": "Additional charges apply for travel outside NYC. Equipment rental included.",
    "location": "Manhattan, New York",
    "city": "New York",
    "state": "NY",
    "country": "USA",
    "service_areas": "Manhattan, Brooklyn, Queens, Bronx, Westchester",
    "capacity": 500,
    "duration": "4-8 hours",
    "features": "Sound system, lighting, MC services, custom playlist, LED setup",
    "terms_and_conditions": "50% deposit required to confirm booking. Balance due 1 week before event.",
    "cancellation_policy": "Full refund if cancelled 30+ days before. 50% refund if cancelled 15-30 days. No refund if cancelled within 15 days.",
    "featured_image": "https://api.example.com/media/services/dj-wedding-1.jpg",
    "video_url": "https://youtube.com/watch?v=dj-sample-video",
    "images": [
        {
            "id": 1,
            "image": "https://api.example.com/media/service_gallery/dj-setup-1.jpg",
            "caption": "Sound setup at wedding",
            "order": 0,
            "created_at": "2024-01-15T10:30:00Z"
        },
        {
            "id": 2,
            "image": "https://api.example.com/media/service_gallery/dj-performing-1.jpg",
            "caption": "DJ performing at event",
            "order": 1,
            "created_at": "2024-01-15T10:31:00Z"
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
        "last_name": "Doe",
        "phone": "+1-555-0123"
    },
    "provider_business_name": "Elite DJ Services",
    "provider_profile": {
        "id": 5,
        "user": 5,
        "business_name": "Elite DJ Services",
        "business_description": "We provide premium DJ services for all occasions with state-of-the-art equipment.",
        "business_email": "contact@elitedjservices.com",
        "city": "New York",
        "state": "NY",
        "country": "USA",
        "website": "https://elitedjservices.com",
        "facebook": "https://facebook.com/elitedjservices",
        "instagram": "https://instagram.com/elitedjservices"
    },
    "is_favorited": false,
    "created_at": "2024-01-15T10:30:00Z",
    "updated_at": "2024-01-20T14:15:00Z"
}
```

---

## POST /api/services/ - Create Service

### Request Payload

```json
{
    "title": "Wedding DJ Services",
    "slug": "wedding-dj-services",
    "description": "Professional DJ for wedding events with 15 years of experience. We provide high-quality sound systems, lighting, and MC services. Our DJs specialize in reading the crowd and creating the perfect atmosphere for your special day.",
    "category": 1,
    "event_types": [1, 2],
    "pricing_type": "hourly",
    "base_price": "150.00",
    "max_price": "300.00",
    "price_details": "Additional charges apply for travel outside NYC. Equipment rental included. Overtime rates: $50/hour after 8 hours.",
    "location": "Manhattan, New York",
    "city": "New York",
    "state": "NY",
    "country": "USA",
    "service_areas": "Manhattan, Brooklyn, Queens, Bronx, Westchester",
    "capacity": 500,
    "duration": "4-8 hours",
    "features": "Sound system, lighting, MC services, custom playlist, LED setup, wireless microphones",
    "terms_and_conditions": "50% deposit required to confirm booking. Balance due 1 week before event. Cancellation: contact us for terms.",
    "cancellation_policy": "Full refund if cancelled 30+ days before. 50% refund if cancelled 15-30 days. No refund if cancelled within 15 days.",
    "featured_image": "https://api.example.com/media/services/dj-wedding.jpg",
    "video_url": "https://youtube.com/watch?v=dj-demo-video",
    "status": "published"
}
```

### Response (201 Created)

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
    "service_areas": "Manhattan, Brooklyn, Queens, Bronx, Westchester",
    "capacity": 500,
    "duration": "4-8 hours",
    "features": "Sound system, lighting, MC services, custom playlist, LED setup",
    "terms_and_conditions": "50% deposit required to confirm booking...",
    "cancellation_policy": "Full refund if cancelled 30+ days before...",
    "featured_image": "https://api.example.com/media/services/dj-wedding.jpg",
    "video_url": "https://youtube.com/watch?v=dj-demo-video",
    "status": "published",
    "images": [],
    "created_at": "2024-01-20T10:30:00Z"
}
```

### Validation Errors

#### Error 1: Not a Service Provider

```json
{
    "detail": "Only Service Providers can perform this action. Please register as a Service Provider."
}
```

#### Error 2: Missing Service Category

```json
{
    "detail": "You must set a service category in your profile before creating services. Edit your Service Provider profile to select a category."
}
```

#### Error 3: Invalid Price

```json
{
    "base_price": ["Base price must be greater than 0."]
}
```

#### Error 4: Wrong Category

```json
{
    "category": ["You can only create services in your primary category: DJ. Edit your profile to change your service category."]
}
```

#### Error 5: Missing Required Fields

```json
{
    "title": ["This field may not be blank."],
    "description": ["This field may not be blank."],
    "category": ["This field is required."],
    "event_types": ["This field may not be null."],
    "base_price": ["This field is required."],
    "city": ["This field may not be blank."],
    "country": ["This field may not be blank."]
}
```

---

## GET /api/services/ - List Services

### Query Parameters & Examples

```bash
# Get all published services
GET /api/services/?status=published

# Get DJ services in New York under $300
GET /api/services/?category=dj&city=New%20York&max_price=300

# Get highly-rated wedding services
GET /api/services/?event_type=wedding&min_rating=4.0&ordering=-average_rating

# Search and filter
GET /api/services/?search=professional&pricing_type=hourly

# Complex filter
GET /api/services/?category=photographer&city=New%20York&min_price=200&max_price=1000&min_rating=4.5&status=published
```

### Response (200 OK)

```json
{
    "count": 15,
    "next": "http://api.example.com/api/services/?page=2",
    "previous": null,
    "results": [
        {
            "id": 42,
            "slug": "wedding-dj-services",
            "title": "Wedding DJ Services",
            "description": "Professional DJ for wedding events with 15 years of experience",
            "category": {
                "id": 1,
                "name": "DJ",
                "slug": "dj",
                "description": "DJ Services",
                "image": "https://api.example.com/media/category_images/dj.jpg",
                "is_active": true,
                "service_count": 12
            },
            "event_types": [
                {
                    "id": 1,
                    "name": "Wedding",
                    "slug": "wedding",
                    "description": "Wedding events",
                    "icon": "heart",
                    "is_active": true
                }
            ],
            "base_price": "150.00",
            "max_price": "300.00",
            "pricing_type": "hourly",
            "city": "New York",
            "state": "NY",
            "country": "USA",
            "featured_image": "https://api.example.com/media/services/dj-1.jpg",
            "featured_image_url": "https://api.example.com/media/services/dj-1.jpg",
            "average_rating": 4.8,
            "total_reviews": 24,
            "provider_name": "John Doe",
            "provider_business_name": "Elite DJ Services",
            "is_featured": true,
            "views_count": 245
        },
        {
            "id": 43,
            "slug": "corporate-dj-services",
            "title": "Corporate Event DJ",
            "description": "DJ services for corporate events and conferences",
            "category": {
                "id": 1,
                "name": "DJ",
                "slug": "dj"
            },
            "base_price": "200.00",
            "pricing_type": "hourly",
            "city": "New York",
            "state": "NY",
            "country": "USA",
            "average_rating": 4.5,
            "total_reviews": 18,
            "provider_business_name": "Professional Events DJ",
            "views_count": 189
        }
    ]
}
```

---

## GET /api/services/<slug>/ - Service Details

### Request

```bash
GET /api/services/wedding-dj-services/
```

### Response (200 OK)

```json
{
    "id": 42,
    "slug": "wedding-dj-services",
    "title": "Wedding DJ Services",
    "description": "Professional DJ for wedding events with 15 years of experience. We provide high-quality sound systems, lighting, and MC services.",
    "category": {
        "id": 1,
        "name": "DJ",
        "slug": "dj",
        "description": "DJ and music entertainment services",
        "image": "https://api.example.com/media/category_images/dj.jpg",
        "is_active": true
    },
    "event_types": [
        {
            "id": 1,
            "name": "Wedding",
            "slug": "wedding",
            "description": "Wedding ceremonies and receptions",
            "icon": "heart",
            "is_active": true
        },
        {
            "id": 2,
            "name": "Birthday Party",
            "slug": "birthday-party",
            "description": "Birthday celebrations",
            "icon": "cake",
            "is_active": true
        }
    ],
    "pricing_type": "hourly",
    "base_price": "150.00",
    "max_price": "300.00",
    "price_details": "Additional charges apply for travel outside NYC. Equipment rental included.",
    "location": "Manhattan, New York",
    "city": "New York",
    "state": "NY",
    "country": "USA",
    "service_areas": "Manhattan, Brooklyn, Queens, Bronx, Westchester",
    "capacity": 500,
    "duration": "4-8 hours",
    "features": "Sound system, lighting, MC services, custom playlist, LED setup",
    "terms_and_conditions": "50% deposit required to confirm booking. Balance due 1 week before event.",
    "cancellation_policy": "Full refund if cancelled 30+ days before. 50% refund if cancelled 15-30 days.",
    "featured_image": "https://api.example.com/media/services/dj-1.jpg",
    "video_url": "https://youtube.com/watch?v=dj-sample",
    "images": [
        {
            "id": 1,
            "image": "https://api.example.com/media/service_gallery/dj-1.jpg",
            "caption": "Sound setup",
            "order": 0,
            "created_at": "2024-01-15T10:30:00Z"
        },
        {
            "id": 2,
            "image": "https://api.example.com/media/service_gallery/dj-2.jpg",
            "caption": "DJ performing",
            "order": 1,
            "created_at": "2024-01-15T10:31:00Z"
        }
    ],
    "status": "published",
    "is_featured": true,
    "views_count": 246,
    "average_rating": 4.8,
    "total_reviews": 24,
    "total_bookings": 12,
    "provider": {
        "id": 5,
        "email": "dj@example.com",
        "username": "johndoe",
        "first_name": "John",
        "last_name": "Doe",
        "phone": "+1-555-0123"
    },
    "provider_business_name": "Elite DJ Services",
    "provider_profile": {
        "id": 5,
        "user": 5,
        "business_name": "Elite DJ Services",
        "business_description": "We provide premium DJ services for all occasions...",
        "business_email": "contact@elitedjservices.com",
        "business_phone": "+1-555-0123",
        "city": "New York",
        "state": "NY",
        "country": "USA",
        "website": "https://elitedjservices.com",
        "facebook": "https://facebook.com/elitedjservices",
        "instagram": "https://instagram.com/elitedjservices"
    },
    "is_favorited": false,
    "created_at": "2024-01-15T10:30:00Z",
    "updated_at": "2024-01-20T14:15:00Z"
}
```

---

## PUT /api/services/<slug>/ - Update Service

### Request

```json
{
    "title": "Premium Wedding DJ Services",
    "slug": "wedding-dj-services",
    "description": "Professional DJ for wedding events with 15 years of experience",
    "category": 1,
    "event_types": [1, 2],
    "pricing_type": "hourly",
    "base_price": "200.00",
    "max_price": "400.00",
    "price_details": "Premium service with upgraded equipment",
    "location": "Manhattan, New York",
    "city": "New York",
    "state": "NY",
    "country": "USA",
    "service_areas": "Manhattan, Brooklyn, Queens, Bronx, Westchester",
    "capacity": 500,
    "duration": "4-8 hours",
    "features": "Sound system, lighting, MC services, custom playlist, LED setup",
    "terms_and_conditions": "50% deposit required",
    "cancellation_policy": "Full refund if cancelled 30+ days before",
    "status": "published"
}
```

### Response (200 OK)

```json
{
    "id": 42,
    "slug": "wedding-dj-services",
    "title": "Premium Wedding DJ Services",
    "base_price": "200.00",
    "max_price": "400.00",
    "status": "published",
    "updated_at": "2024-01-21T10:30:00Z"
}
```

### Error: Not the Owner

```json
{
    "detail": "You don't have permission to modify this service. Only the service owner can make changes."
}
```

---

## PATCH /api/services/<slug>/ - Partial Update

### Request

```json
{
    "title": "Premium Wedding DJ Services",
    "base_price": "200.00"
}
```

### Response (200 OK)

```json
{
    "id": 42,
    "slug": "wedding-dj-services",
    "title": "Premium Wedding DJ Services",
    "base_price": "200.00",
    "updated_at": "2024-01-21T10:30:00Z"
}
```

---

## DELETE /api/services/<slug>/ - Delete Service

### Request

```bash
DELETE /api/services/wedding-dj-services/
Authorization: Bearer <TOKEN>
```

### Response (204 No Content)

```
(Empty body)
```

### Error: Not the Owner

```json
{
    "detail": "You don't have permission to modify this service. Only the service owner can make changes."
}
```

---

## GET /api/services/my-services/ - Provider's Services

### Request

```bash
GET /api/services/my-services/
Authorization: Bearer <PROVIDER_TOKEN>
```

### Response (200 OK)

```json
{
    "count": 5,
    "next": null,
    "previous": null,
    "results": [
        {
            "id": 42,
            "slug": "wedding-dj-services",
            "title": "Wedding DJ Services",
            "description": "Professional DJ for wedding events",
            "category": {
                "id": 1,
                "name": "DJ",
                "slug": "dj"
            },
            "event_types": [1, 2],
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
            "id": 43,
            "slug": "corporate-events-dj",
            "title": "Corporate Events DJ",
            "status": "draft",
            "created_at": "2024-01-20T10:30:00Z"
        },
        {
            "id": 44,
            "slug": "birthday-dj-services",
            "title": "Birthday DJ Services",
            "status": "inactive",
            "created_at": "2024-01-18T10:30:00Z"
        }
    ]
}
```

### Error: Not a Service Provider

```json
{
    "detail": "Only Service Providers can perform this action."
}
```

---

## Service Status Values

| Status | Visibility | Use Case |
|--------|-----------|----------|
| `draft` | Hidden from public | Service being created/edited |
| `published` | Visible in public listing | Service is ready and available |
| `inactive` | Hidden from public | Service is temporarily or permanently unavailable |

---

## Pricing Type Values

| Type | Description | Example |
|------|-------------|---------|
| `hourly` | Charged per hour | $150/hour |
| `daily` | Charged per day | $800/day |
| `package` | Fixed package price | $2,000 for complete package |
| `custom` | Custom quote needed | Contact for quote |

---

## Service Categories

To get available categories:

```bash
GET /api/services/categories/

Response:
{
    "count": 5,
    "results": [
        {
            "id": 1,
            "name": "DJ",
            "slug": "dj",
            "description": "DJ and music entertainment",
            "image": "https://...",
            "is_active": true,
            "service_count": 12
        },
        {
            "id": 2,
            "name": "Photographer",
            "slug": "photographer",
            "description": "Photography services",
            "image": "https://...",
            "is_active": true,
            "service_count": 8
        }
    ]
}
```

---

## Event Types

To get available event types:

```bash
GET /api/services/event-types/

Response:
{
    "count": 10,
    "results": [
        {
            "id": 1,
            "name": "Wedding",
            "slug": "wedding",
            "description": "Wedding ceremonies and receptions",
            "icon": "heart",
            "is_active": true
        },
        {
            "id": 2,
            "name": "Birthday Party",
            "slug": "birthday-party",
            "description": "Birthday celebrations",
            "icon": "cake",
            "is_active": true
        }
    ]
}
```

---

## Common HTTP Status Codes

| Code | Meaning | Scenario |
|------|---------|----------|
| 200 | OK | GET/PUT/PATCH successful |
| 201 | Created | POST successful |
| 204 | No Content | DELETE successful |
| 400 | Bad Request | Validation error in request |
| 403 | Forbidden | Permission denied (not provider, not owner) |
| 404 | Not Found | Service slug doesn't exist |
| 500 | Server Error | Unexpected server error |

---

## Example curl Commands

### Create Service

```bash
curl -X POST http://localhost:8000/api/services/ \
  -H "Authorization: Bearer YOUR_PROVIDER_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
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
  }'
```

### Get Public Services

```bash
curl http://localhost:8000/api/services/?category=dj&city=New%20York
```

### Get Provider's Services

```bash
curl http://localhost:8000/api/services/my-services/ \
  -H "Authorization: Bearer YOUR_PROVIDER_TOKEN"
```

### Update Service

```bash
curl -X PATCH http://localhost:8000/api/services/wedding-dj-services/ \
  -H "Authorization: Bearer YOUR_PROVIDER_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Premium Wedding DJ Services",
    "base_price": "200.00"
  }'
```

### Delete Service

```bash
curl -X DELETE http://localhost:8000/api/services/wedding-dj-services/ \
  -H "Authorization: Bearer YOUR_PROVIDER_TOKEN"
```
