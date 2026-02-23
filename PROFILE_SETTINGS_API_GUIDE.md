# Profile Settings API Integration Guide

## Overview
This guide explains the API endpoints used in the Profile Settings implementation and how to integrate them with your Django backend.

---

## API Endpoints

### 1. Update Profile (Patch Personal Information)

**Endpoint**: `PATCH /api/auth/profile/`

**Request Headers**:
```http
Content-Type: application/json
Authorization: Bearer {accessToken}
```

**Request Body**:
```json
{
  "first_name": "John",
  "last_name": "Doe",
  "email": "john@example.com",
  "phone_number": "+1-234-567-8900"
}
```

**Response** (200 OK):
```json
{
  "id": 1,
  "first_name": "John",
  "last_name": "Doe",
  "email": "john@example.com",
  "phone_number": "+1-234-567-8900",
  "avatar": "https://api.example.com/media/avatars/user_1.jpg",
  "user_type": "customer",
  "created_at": "2024-01-20T10:00:00Z",
  "updated_at": "2024-01-24T15:30:00Z"
}
```

**Error** (400 Bad Request):
```json
{
  "email": ["User with this email already exists"]
}
```

---

### 2. Upload Avatar

**Endpoint**: `PATCH /api/auth/profile/`

**Request Headers**:
```http
Content-Type: multipart/form-data
Authorization: Bearer {accessToken}
```

**Request Body**:
```
Form Data:
- avatar: [File object] (JPG, PNG, or WebP; max 5 MB)
```

**Response** (200 OK):
```json
{
  "id": 1,
  "first_name": "John",
  "last_name": "Doe",
  "email": "john@example.com",
  "phone_number": "+1-234-567-8900",
  "avatar": "https://api.example.com/media/avatars/user_1_abc123.jpg",
  "user_type": "customer",
  "created_at": "2024-01-20T10:00:00Z",
  "updated_at": "2024-01-24T15:32:00Z"
}
```

**Frontend Code Example**:
```javascript
const uploadAvatar = async (file) => {
  const formData = new FormData();
  formData.append('avatar', file);

  const response = await api.patch('/auth/profile/', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });

  return response.data;
};
```

---

### 3. Change Password

**Endpoint**: `POST /api/auth/change-password/`

**Request Headers**:
```http
Content-Type: application/json
Authorization: Bearer {accessToken}
```

**Request Body**:
```json
{
  "old_password": "OldPassword123!",
  "new_password": "NewSecurePassword456!"
}
```

**Response** (200 OK):
```json
{
  "detail": "Password changed successfully"
}
```

**Error** (400 Bad Request):
```json
{
  "old_password": ["Old password is incorrect"]
}
```

OR:

```json
{
  "new_password": ["Password too short. Must be at least 8 characters."]
}
```

---

## Backend Implementation Requirements

### Django User Model Extension

Your user model should support these fields:

```python
class CustomUser(AbstractUser):
    user_type = models.CharField(
        max_length=20,
        choices=[('customer', 'Customer'), ('provider', 'Service Provider')],
        default='customer'
    )
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    
    class Meta:
        db_table = 'users_customuser'
```

### Serializer Implementation

```python
# serializers.py
from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id', 'first_name', 'last_name', 'email', 
            'phone_number', 'avatar', 'user_type',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'user_type', 'created_at', 'updated_at']
    
    def validate_avatar(self, value):
        if value:
            if value.size > 5 * 1024 * 1024:  # 5 MB
                raise serializers.ValidationError("Avatar must be smaller than 5 MB")
            
            allowed_types = ['image/jpeg', 'image/png', 'image/webp']
            if value.content_type not in allowed_types:
                raise serializers.ValidationError("Only JPG, PNG, and WebP are allowed")
        
        return value

class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True, required=True)
    new_password = serializers.CharField(write_only=True, required=True)
    
    def validate_new_password(self, value):
        if len(value) < 8:
            raise serializers.ValidationError("Password must be at least 8 characters")
        return value
    
    def validate(self, data):
        user = self.context['request'].user
        
        if not user.check_password(data['old_password']):
            raise serializers.ValidationError(
                {'old_password': 'Old password is incorrect'}
            )
        
        if data['old_password'] == data['new_password']:
            raise serializers.ValidationError(
                {'new_password': 'New password must be different from old password'}
            )
        
        return data
```

### Views Implementation

```python
# views.py
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import get_user_model

User = get_user_model()

class UserProfileUpdateView(generics.UpdateAPIView):
    """Update user profile information and avatar"""
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]
    
    def get_object(self):
        return self.request.user
    
    def patch(self, request, *args, **kwargs):
        user = self.get_object()
        serializer = self.get_serializer(user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def change_password_view(request):
    """Change user password"""
    serializer = ChangePasswordSerializer(
        data=request.data,
        context={'request': request}
    )
    serializer.is_valid(raise_exception=True)
    
    user = request.user
    user.set_password(serializer.validated_data['new_password'])
    user.save()
    
    return Response(
        {'detail': 'Password changed successfully'},
        status=status.HTTP_200_OK
    )
```

### URL Configuration

```python
# urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('auth/profile/', views.UserProfileUpdateView.as_view(), name='profile-update'),
    path('auth/change-password/', views.change_password_view, name='change-password'),
    # ... other URLs
]
```

---

## Frontend Integration

### Using the API with Frontend Components

**In PersonalInfoForm.js**:
```javascript
const handleSubmit = async (e) => {
  e.preventDefault();
  
  try {
    setLoading(true);
    
    const submitData = {
      first_name: formData.first_name,
      last_name: formData.last_name,
      email: formData.email,
      phone_number: formData.phone_number,
    };
    
    // Make PATCH request to update profile
    const response = await api.patch('/auth/profile/', submitData);
    
    // Update user in AuthContext
    updateUser(response.data);
    
    toast.success('Profile updated successfully');
  } catch (error) {
    toast.error(error.response?.data?.detail || 'Failed to update profile');
  } finally {
    setLoading(false);
  }
};
```

**In SecurityForm.js**:
```javascript
const handleSubmit = async (e) => {
  e.preventDefault();
  
  try {
    setLoading(true);
    
    // Make POST request to change password
    await api.post('/auth/change-password/', {
      old_password: formData.old_password,
      new_password: formData.new_password,
    });
    
    toast.success('Password changed successfully');
    
    // Clear form
    setFormData({
      old_password: '',
      new_password: '',
      confirm_password: '',
    });
  } catch (error) {
    const errorData = error.response?.data;
    
    if (errorData?.old_password) {
      setErrors({ old_password: errorData.old_password[0] });
    } else {
      toast.error(errorData?.detail || 'Failed to change password');
    }
  } finally {
    setLoading(false);
  }
};
```

---

## Authentication & Authorization

### JWT Token Management

The frontend uses JWT tokens stored in localStorage:

```javascript
// Request interceptor in api.js
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('accessToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  }
);
```

### Ensure your backend:
1. Validates JWT tokens in `Authorization` header
2. Rejects requests without valid tokens
3. Returns 401 Unauthorized for expired tokens
4. Returns 403 Forbidden for insufficient permissions

---

## Error Handling

### Common Error Scenarios

**1. Invalid Token**
```
Status: 401 Unauthorized
{
  "detail": "Token is invalid or expired"
}
```

**2. Duplicate Email**
```
Status: 400 Bad Request
{
  "email": ["User with this email already exists"]
}
```

**3. Password Too Short**
```
Status: 400 Bad Request
{
  "new_password": ["Password must be at least 8 characters"]
}
```

**4. File Too Large**
```
Status: 400 Bad Request
{
  "avatar": ["Avatar must be smaller than 5 MB"]
}
```

### Frontend Handling

All errors are caught and displayed to users via toast notifications:
```javascript
catch (error) {
  const errorMessage = error.response?.data?.detail 
    || error.response?.data?.message
    || 'An error occurred. Please try again.';
  
  toast.error(errorMessage);
}
```

---

## Testing the Endpoints

### Using cURL

**Update Profile**:
```bash
curl -X PATCH http://localhost:8000/api/auth/profile/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "John",
    "last_name": "Doe",
    "email": "john@example.com",
    "phone_number": "+1234567890"
  }'
```

**Upload Avatar**:
```bash
curl -X PATCH http://localhost:8000/api/auth/profile/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "avatar=@/path/to/image.jpg"
```

**Change Password**:
```bash
curl -X POST http://localhost:8000/api/auth/change-password/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "old_password": "OldPassword123!",
    "new_password": "NewPassword456!"
  }'
```

### Using Postman

1. Set `Authorization` header to `Bearer {token}`
2. For file uploads, use `Form-data` type
3. For JSON, use `raw` type with JSON content-type

---

## Best Practices

### Backend
✅ Always validate file uploads (size, type, dimensions)
✅ Hash passwords using Django's built-in functions
✅ Use atomic transactions for multi-step operations
✅ Log security-relevant actions (password changes, etc.)
✅ Implement rate limiting on sensitive endpoints
✅ Return clear error messages for validation failures

### Frontend
✅ Validate before sending (file type, size, form data)
✅ Show loading states during submission
✅ Display clear error messages to users
✅ Use secure token storage (httpOnly cookies if possible)
✅ Implement request debouncing for file uploads
✅ Clear sensitive data after form submission

---

## API Response Format

All responses follow this format:

**Success (200, 201, 202)**:
```json
{
  "id": 1,
  "first_name": "John",
  // ... data fields
}
```

**Error**:
```json
{
  "field": ["Error message"],
  "detail": "General error message"
}
```

---

## Rate Limiting Recommendations

For production, consider adding rate limits:

```python
# In settings.py
REST_FRAMEWORK = {
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle'
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '100/hour',
        'user': '1000/hour',
        'change-password': '5/hour',  # Stricter for sensitive endpoints
    }
}
```

---

## Conclusion

This API integration provides secure, user-friendly profile management with:
- ✅ Personal information updates
- ✅ Avatar upload with validation
- ✅ Password change with security checks
- ✅ Comprehensive error handling
- ✅ JWT authentication

For any questions or issues, refer to the main implementation documentation.
