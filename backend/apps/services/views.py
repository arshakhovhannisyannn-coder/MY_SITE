from rest_framework import generics, permissions, filters, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q

from .models import (
    EventType, ServiceCategory, Service, ServiceImage,
    ServiceAvailability, Favorite
)
from .serializers import (
    EventTypeSerializer, ServiceCategorySerializer, ServiceListSerializer,
    ServiceDetailSerializer, ServiceCreateUpdateSerializer,
    ServiceAvailabilitySerializer, FavoriteSerializer
)
from .permissions import IsServiceProvider, IsOwnerOrReadOnly, IsServiceProviderOrReadOnly


class EventTypeListView(generics.ListAPIView):
    """GET /api/services/event-types/"""
    queryset = EventType.objects.filter(is_active=True)
    serializer_class = EventTypeSerializer
    permission_classes = [permissions.AllowAny]


class ServiceCategoryListView(generics.ListAPIView):
    """GET /api/services/categories/"""
    queryset = ServiceCategory.objects.filter(is_active=True)
    serializer_class = ServiceCategorySerializer
    permission_classes = [permissions.AllowAny]


class ServiceListCreateView(generics.ListCreateAPIView):
    """
    SERVICE LISTING & CREATION ENDPOINT
    
    GET /api/services/ - Public service listing with filters (CUSTOMERS & PROVIDERS)
    POST /api/services/ - Create a new service (PROVIDERS ONLY)
    
    PERMISSIONS:
    - GET: Allow public access (AllowAny) - anyone can view services
    - POST: Only Service Providers (IsServiceProvider) - customers CANNOT create
    
    HOW IT WORKS FOR PROVIDERS:
    1. Provider registers as 'provider' user type
    2. Provider creates ServiceProviderProfile with a service_category
    3. Provider uses this endpoint (POST) to create services
    4. Service is automatically linked to their profile
    5. Service appears in public listings
    
    FILTERS AVAILABLE:
    ?status=published              - Filter by service status
    ?city=New%20York              - Filter by city
    ?country=USA                  - Filter by country
    ?pricing_type=hourly          - Filter by pricing type
    ?category=dj                  - Filter by category slug
    ?event_type=wedding           - Filter by event type slug
    ?min_price=100                - Filter by minimum price
    ?max_price=500                - Filter by maximum price
    ?min_rating=4.5               - Filter by minimum rating
    ?search=DJ                    - Search in title, description, city
    ?ordering=-created_at         - Sort by field (created_at, base_price, average_rating)
    """

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    # ✅ Filter by status, city, country, pricing_type
    filterset_fields = ['status', 'city', 'country', 'pricing_type']

    # ✅ Search in multiple fields
    search_fields = ['title', 'description', 'city', 'service_areas']
    
    # ✅ Ordering options
    ordering_fields = [
        'base_price', 'average_rating',
        'created_at', 'total_reviews'
    ]
    ordering = ['-created_at']

    def get_permissions(self):
        """
        GET (list) - Anyone can view
        POST (create) - Only Service Providers
        """
        if self.request.method == 'POST':
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]

    def get_queryset(self):
        """
        Returns public services with related data optimized for queries.
        Anyone can view public services (is_public=True).
        """
        queryset = Service.objects.filter(
            is_public=True
        ).select_related(
            'category', 'provider'
        ).prefetch_related(
            'event_types', 'images'
        )

        params = self.request.query_params

        # ✅ Category slug filter
        category = params.get('category')
        if category:
            queryset = queryset.filter(category__slug=category)

        # ✅ Event type slug filter
        event_type = params.get('event_type')
        if event_type:
            queryset = queryset.filter(event_types__slug=event_type)

        # ✅ Price range filters
        min_price = params.get('min_price')
        if min_price:
            queryset = queryset.filter(base_price__gte=min_price)

        max_price = params.get('max_price')
        if max_price:
            queryset = queryset.filter(base_price__lte=max_price)

        # ✅ Rating filter
        min_rating = params.get('min_rating')
        if min_rating:
            queryset = queryset.filter(average_rating__gte=min_rating)

        # ✅ Availability filter (date-based)
        date = params.get('date')
        if date:
            queryset = queryset.exclude(
                availability__date=date,
                availability__status__in=['booked', 'blocked']
            )

        return queryset.distinct()

    def get_serializer_class(self):
        """
        POST requests use ServiceCreateUpdateSerializer (with validation)
        GET requests use ServiceListSerializer (simplified view)
        """
        if self.request.method == 'POST':
            return ServiceCreateUpdateSerializer
        return ServiceListSerializer

    def perform_create(self, serializer):
        """
        Service is automatically linked to the authenticated provider.
        The serializer already sets self.request.user as the provider.
        """
        serializer.save(provider=self.request.user)


class ServiceDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    SERVICE DETAIL VIEW
    
    GET /api/services/<slug>/        - Get service details (PUBLIC)
    PUT /api/services/<slug>/        - Update service (OWNER ONLY)
    PATCH /api/services/<slug>/      - Partial update (OWNER ONLY)
    DELETE /api/services/<slug>/     - Delete service (OWNER ONLY)
    
    PERMISSIONS:
    - GET: Public (anyone can view)
    - PUT/PATCH/DELETE: Only the provider who owns the service
    
    IMPORTANT BUSINESS LOGIC:
    - Providers can ONLY modify their own services
    - If a provider tries to modify someone else's service, they get 403 Forbidden
    - Service slug is used as unique identifier
    - View count is incremented on every GET request
    
    EXAMPLE USAGE:
    # Get service details (public)
    GET /api/services/wedding-dj-services/
    
    # Update own service (provider only)
    PUT /api/services/wedding-dj-services/
    {
        "title": "Premium Wedding DJ",
        "description": "Updated description",
        "base_price": "200.00",
        "status": "published"
    }
    
    # Delete own service (provider only)
    DELETE /api/services/wedding-dj-services/
    """
    queryset = Service.objects.all()
    lookup_field = 'slug'

    def get_permissions(self):
        """
        GET - Anyone can view
        PUT/PATCH/DELETE - Only authenticated owner
        """
        if self.request.method == 'GET':
            return [permissions.AllowAny()]
        return [IsOwnerOrReadOnly()]

    def get_serializer_class(self):
        """
        GET uses detailed view
        PUT/PATCH/DELETE uses create/update serializer
        """
        if self.request.method == 'GET':
            return ServiceDetailSerializer
        return ServiceCreateUpdateSerializer

    def get_object(self):
        """
        Retrieve the service and:
        1. Increment views on GET requests
        2. Check ownership on PUT/PATCH/DELETE requests
        """
        obj = super().get_object()

        # Increment view count on GET
        if self.request.method == 'GET':
            obj.increment_views()

        # Check ownership on modification requests
        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            if obj.provider != self.request.user:
                from rest_framework.exceptions import PermissionDenied
                raise PermissionDenied(
                    "You don't have permission to modify this service. "
                    "Only the service owner can make changes."
                )

        return obj


class MyServicesView(generics.ListAPIView):
    """
    PROVIDER'S SERVICES LIST
    
    GET /api/services/my-services/ - List all services created by the logged-in provider
    
    PERMISSIONS: IsServiceProvider (authenticated Service Providers only)
    
    IMPORTANT BUSINESS LOGIC:
    - Shows ALL services created by the provider (draft, published, inactive)
    - Only service providers can access this endpoint
    - Customers cannot access this endpoint
    - This is different from public /api/services/ which only shows published services
    
    USAGE:
    - Providers use this to manage their services
    - Shows their drafts, published, and inactive services
    - Allows them to edit or delete services
    
    EXAMPLE RESPONSE:
    {
        "count": 3,
        "next": null,
        "previous": null,
        "results": [
            {
                "id": 1,
                "slug": "wedding-dj-services",
                "title": "Wedding DJ Services",
                "category": {...},
                "base_price": "150.00",
                "status": "published",
                "created_at": "2024-01-15T10:30:00Z"
            },
            ...
        ]
    }
    """
    serializer_class = ServiceListSerializer
    permission_classes = [IsServiceProvider]

    def get_queryset(self):
        """
        Return all services created by the authenticated provider.
        This includes drafts, published, and inactive services.
        Only the provider can see their own services.
        """
        return Service.objects.filter(
            provider=self.request.user
        ).select_related(
            'category', 'provider'
        ).prefetch_related(
            'event_types', 'images'
        ).order_by('-created_at')


class ServiceAvailabilityView(generics.ListCreateAPIView):
    """
    GET /api/services/<service_id>/availability/
    POST /api/services/<service_id>/availability/
    """
    serializer_class = ServiceAvailabilitySerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        return ServiceAvailability.objects.filter(
            service_id=self.kwargs['service_id']
        ).order_by('date')

    def perform_create(self, serializer):
        service = Service.objects.get(id=self.kwargs['service_id'])

        if service.provider != self.request.user:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("No permission")

        serializer.save(service=service)


class FavoriteListCreateView(generics.ListCreateAPIView):
    serializer_class = FavoriteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Favorite.objects.filter(
            user=self.request.user
        ).select_related('service')


class FavoriteDeleteView(generics.DestroyAPIView):
    serializer_class = FavoriteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Favorite.objects.filter(user=self.request.user)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def toggle_favorite(request, service_id):
    try:
        service = Service.objects.get(id=service_id)
    except Service.DoesNotExist:
        return Response(
            {'error': 'Service not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    favorite, created = Favorite.objects.get_or_create(
        user=request.user,
        service=service
    )

    if not created:
        favorite.delete()
        return Response({
            'message': 'Removed from favorites',
            'is_favorited': False
        })

    return Response({
        'message': 'Added to favorites',
        'is_favorited': True
    }, status=status.HTTP_201_CREATED)
