# Service Management - Quick Reference Card

## 🚀 Quick Start Commands

### Create a Service (Provider)
```bash
curl -X POST http://localhost:8000/api/services/ \
  -H "Authorization: Bearer PROVIDER_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Wedding DJ Services",
    "description": "Professional DJ...",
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

### Get Provider's Services
```bash
curl http://localhost:8000/api/services/my-services/ \
  -H "Authorization: Bearer PROVIDER_TOKEN"
```

### Get All Published Services (Public)
```bash
curl http://localhost:8000/api/services/
```

### Update Own Service
```bash
curl -X PATCH http://localhost:8000/api/services/wedding-dj-services/ \
  -H "Authorization: Bearer PROVIDER_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"base_price": "200.00", "status": "published"}'
```

### Delete Own Service
```bash
curl -X DELETE http://localhost:8000/api/services/wedding-dj-services/ \
  -H "Authorization: Bearer PROVIDER_TOKEN"
```

---

## 📋 Permission Rules

| Action | Customer | Provider | Requirement |
|--------|----------|----------|-------------|
| View published services | ✅ | ✅ | None |
| Create service | ❌ | ✅ | user_type='provider', service_category set |
| Edit own service | ❌ | ✅ | Must be owner |
| Delete own service | ❌ | ✅ | Must be owner |
| View own services | ❌ | ✅ | user_type='provider', service_category set |

---

## 🔑 Key Files

| File | Purpose |
|------|---------|
| `backend/apps/services/permissions.py` | Permission classes (IsServiceProvider, IsOwnerOrReadOnly) |
| `backend/apps/services/serializers.py` | ServiceCreateUpdateSerializer with validation |
| `backend/apps/services/views.py` | API endpoints with proper permissions |

---

## 📍 API Endpoints

### Provider Endpoints
```
POST   /api/services/                 Create service (403 if not provider)
GET    /api/services/my-services/     List provider's services
PUT    /api/services/<slug>/          Update own service (403 if not owner)
PATCH  /api/services/<slug>/          Partial update own service
DELETE /api/services/<slug>/          Delete own service (403 if not owner)
```

### Public Endpoints
```
GET    /api/services/                 List published services (filters, search)
GET    /api/services/<slug>/          Service details
GET    /api/services/categories/      Service categories
GET    /api/services/event-types/     Event types
```

---

## 🛡️ Error Codes

| Status | Meaning | Example |
|--------|---------|---------|
| 400 | Validation error | Invalid price, missing category |
| 403 | Permission denied | Not provider, not owner, missing category |
| 404 | Not found | Service slug doesn't exist |
| 201 | Created | Service successfully created |
| 200 | Success | GET/PUT/PATCH successful |
| 204 | Deleted | DELETE successful |

---

## ✅ Provider Requirements Checklist

Before a provider can create a service:

- [ ] User registered with `user_type = 'provider'`
- [ ] ServiceProviderProfile created
- [ ] `service_category` set in ServiceProviderProfile (NOT null)
- [ ] Auth token obtained

If any of these are missing, provider gets 403 Forbidden.

---

## 📱 Frontend Integration

### Show "Add Service" Only for Providers
```jsx
const { user } = useContext(AuthContext);

if (user?.user_type === 'provider') {
    return <button onClick={() => navigate('/services/new')}>+ Add Service</button>;
}
```

### Service Creation Form Fields
```javascript
{
    title: string,              // Required
    description: string,        // Required
    category: number,           // Required - Category ID
    event_types: number[],      // Required - Array of event type IDs
    pricing_type: string,       // Required - hourly|daily|package|custom
    base_price: string,         // Required - Decimal as string
    max_price: string,          // Optional
    price_details: string,      // Optional
    location: string,           // Optional
    city: string,               // Required
    state: string,              // Optional
    country: string,            // Required
    service_areas: string,      // Optional
    capacity: number,           // Optional
    duration: string,           // Optional
    features: string,           // Optional
    terms_and_conditions: string,  // Optional
    cancellation_policy: string,   // Optional
    status: string              // draft|published|inactive
}
```

### My Services Page Route
```javascript
// GET /api/services/my-services/
// Shows all provider's services (draft + published + inactive)
// Allows edit/delete
```

---

## 🔍 Query Parameters

```
GET /api/services/?status=published
GET /api/services/?category=dj&city=New%20York
GET /api/services/?min_price=100&max_price=500
GET /api/services/?min_rating=4.5
GET /api/services/?event_type=wedding
GET /api/services/?search=professional
GET /api/services/?ordering=-created_at
```

---

## 💡 Common Scenarios

### Scenario 1: Customer Tries to Create Service
```
POST /api/services/ (as customer)
Response: 403 Forbidden
Message: "Only Service Providers can perform this action"
```

### Scenario 2: Provider Creates Service
```
POST /api/services/ (as provider with service_category)
Response: 201 Created
Service automatically linked to provider
Slug auto-generated from title
```

### Scenario 3: Provider A Tries to Edit Provider B's Service
```
PUT /api/services/provider-b-service/ (as provider A)
Response: 403 Forbidden
Message: "You don't have permission to modify this service"
```

### Scenario 4: Customer Tries to Create Service Without Provider Profile
```
POST /api/services/ (as user registered but no provider profile)
Response: 403 Forbidden
Message: "Only Service Providers can perform this action"
```

### Scenario 5: Provider Without Service Category Tries to Create Service
```
POST /api/services/ (provider with null service_category)
Response: 400 Bad Request
Message: "You must set a service category in your profile"
```

---

## 🗂️ Service Status Values

| Status | Visibility | Use |
|--------|-----------|-----|
| draft | Hidden | Service being created |
| published | Public | Service is available |
| inactive | Hidden | Service unavailable |

---

## 💰 Pricing Types

| Type | Example |
|------|---------|
| hourly | $150/hour |
| daily | $800/day |
| package | $2,000 for complete package |
| custom | Contact for quote |

---

## 📊 Response Pagination

```json
{
    "count": 150,
    "next": "http://api.example.com/services/?page=2",
    "previous": null,
    "results": [...]
}
```

---

## 🚨 Validation Rules

| Field | Rule |
|-------|------|
| title | Required, max 255 chars |
| description | Required, any length |
| base_price | Required, must be > 0 |
| category | Required, must be provider's category |
| city | Required |
| country | Required |
| status | draft/published/inactive |

---

## 📚 Documentation Files

1. **SERVICE_MANAGEMENT_GUIDE.md** - Complete 400+ line guide
   - Models, permissions, serializers
   - All endpoints documented
   - Business logic & rules
   - Frontend examples
   - Database optimization

2. **SERVICE_SETUP_TESTING.md** - Quick setup guide
   - Testing examples
   - Troubleshooting
   - Quick reference tables

3. **SERVICE_API_SCHEMA.md** - API schema reference
   - Full JSON payloads
   - Error examples
   - curl commands
   - Status codes

4. **IMPLEMENTATION_SUMMARY.md** - This implementation
   - What was implemented
   - Files changed
   - Testing checklist
   - Quick start

---

## ✨ Features

✅ Only Service Providers can create services  
✅ Automatic provider linking  
✅ Service category validation  
✅ Slug auto-generation  
✅ Owner-only edit/delete  
✅ Public service listing with filters  
✅ Provider's service management  
✅ Advanced search and filtering  
✅ Status management (draft/published/inactive)  
✅ Complete error handling  
✅ Comprehensive permissions  
✅ Database query optimization  

---

## 🎯 Next Steps

1. Test all endpoints using the quick start commands
2. Update frontend with service creation form
3. Add "My Services" management page
4. Implement conditional rendering for provider-only features
5. Test permission enforcement
6. Deploy to production

---

## ❓ FAQ

**Q: Can a customer create a service?**  
A: No, they get 403 Forbidden. Only providers can create.

**Q: Can a provider see other providers' services?**  
A: Yes, only in public /api/services/ if status='published'.

**Q: What's the difference between /api/services/ and /api/services/my-services/?**  
A: /api/services/ shows published services (anyone), my-services shows provider's all services (provider only).

**Q: What if provider hasn't set service_category?**  
A: They get 400 Bad Request and must update their profile first.

**Q: Can a provider have multiple services?**  
A: Yes, unlimited. All linked to their user account.

**Q: Can a provider change service category after creating a service?**  
A: Yes, but their profile's service_category determines what category new services belong to.

---

## 📞 Support

For detailed information:
- See SERVICE_MANAGEMENT_GUIDE.md for complete documentation
- See SERVICE_API_SCHEMA.md for API examples
- See SERVICE_SETUP_TESTING.md for testing guide
- See IMPLEMENTATION_SUMMARY.md for implementation details
