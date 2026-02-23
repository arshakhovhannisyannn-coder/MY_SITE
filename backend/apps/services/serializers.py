from rest_framework import serializers
from django.utils.text import slugify
import uuid
from .models import EventType, ServiceCategory, Service, ServiceImage, ServiceAvailability, Favorite
from apps.users.serializers import UserSerializer

# ... (EventTypeSerializer, ServiceCategorySerializer, ServiceImageSerializer և ServiceAvailabilitySerializer-ը մնում են նույնը)

class EventTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventType
        fields = ['id', 'name', 'slug', 'description', 'icon', 'is_active']

class ServiceCategorySerializer(serializers.ModelSerializer):
    service_count = serializers.SerializerMethodField()
    class Meta:
        model = ServiceCategory
        fields = ['id', 'name', 'slug', 'description', 'icon', 'image', 'is_active', 'service_count']
    def get_service_count(self, obj):
        return obj.services.filter(status='published').count()

class ServiceImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceImage
        fields = ['id', 'image', 'caption', 'order', 'created_at']

class ServiceAvailabilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceAvailability
        fields = ['id', 'date', 'status', 'start_time', 'end_time', 'notes']

class ServiceListSerializer(serializers.ModelSerializer):
    category = ServiceCategorySerializer(read_only=True)
    provider_name = serializers.CharField(source='provider.get_full_name', read_only=True)
    provider_business_name = serializers.SerializerMethodField()
    featured_image_url = serializers.SerializerMethodField()
    event_types = EventTypeSerializer(many=True, read_only=True)

    class Meta:
        model = Service
        fields = [
            'id', 'slug', 'title', 'description', 'category', 'event_types',
            'base_price', 'max_price', 'pricing_type', 'city', 'state', 'country',
            'featured_image', 'featured_image_url', 'average_rating', 'total_reviews',
            'provider_name', 'provider_business_name', 'is_featured', 'views_count',
            'status', 'is_public'
        ]

    def get_provider_business_name(self, obj):
        if hasattr(obj.provider, 'provider_profile'):
            return obj.provider.provider_profile.business_name
        return obj.provider.get_full_name()

    def get_featured_image_url(self, obj):
        if obj.featured_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.featured_image.url)
        return None

class ServiceDetailSerializer(serializers.ModelSerializer):
    category = ServiceCategorySerializer(read_only=True)
    event_types = EventTypeSerializer(many=True, read_only=True)
    images = ServiceImageSerializer(many=True, read_only=True)
    provider = UserSerializer(read_only=True)
    provider_business_name = serializers.SerializerMethodField()
    provider_profile = serializers.SerializerMethodField()
    is_favorited = serializers.SerializerMethodField()

    class Meta:
        model = Service
        fields = [
            'id', 'slug', 'title', 'description', 'category', 'event_types',
            'pricing_type', 'base_price', 'max_price', 'price_details',
            'location', 'city', 'state', 'country', 'service_areas',
            'capacity', 'duration', 'features', 'terms_and_conditions',
            'cancellation_policy', 'featured_image', 'video_url', 'images',
            'status', 'is_featured', 'views_count', 'average_rating',
            'total_reviews', 'total_bookings', 'provider', 'provider_business_name',
            'provider_profile', 'is_favorited', 'created_at', 'updated_at'
        ]

    def get_provider_business_name(self, obj):
        if hasattr(obj.provider, 'provider_profile'):
            return obj.provider.provider_profile.business_name
        return obj.provider.get_full_name()

    def get_provider_profile(self, obj):
        if hasattr(obj.provider, 'provider_profile'):
            from apps.users.serializers import ServiceProviderProfileSerializer
            return ServiceProviderProfileSerializer(obj.provider.provider_profile).data
        return None

    def get_is_favorited(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return Favorite.objects.filter(user=request.user, service=obj).exists()
        return False

class ServiceCreateUpdateSerializer(serializers.ModelSerializer):
    event_types = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=EventType.objects.all(),
        required=True
    )
    category = serializers.PrimaryKeyRelatedField(
        queryset=ServiceCategory.objects.all(),
        required=True
    )
    images = ServiceImageSerializer(many=True, read_only=True)
    uploaded_images = serializers.ListField(
        child=serializers.ImageField(),
        write_only=True,
        required=False
    )

    class Meta:
        model = Service
        fields = [
            'id', 'title', 'slug', 'description', 'category', 'event_types',
            'pricing_type', 'base_price', 'max_price', 'price_details',
            'location', 'city', 'state', 'country', 'service_areas',
            'capacity', 'duration', 'features', 'terms_and_conditions',
            'cancellation_policy', 'featured_image', 'video_url', 'status',
            'is_public', 'images', 'uploaded_images', 'created_at', 'provider'
        ]
        # Slug-ը ավելացվել է read_only_fields-ում
        read_only_fields = ['id', 'slug', 'created_at', 'provider']

    def validate_base_price(self, value):
        if value and value <= 0:
            raise serializers.ValidationError("Base price must be greater than 0.")
        return value

    def create(self, validated_data):
        event_types = validated_data.pop('event_types', [])
        uploaded_images = validated_data.pop('uploaded_images', [])

        # Ավտոմատ դնում ենք provider-ին
        validated_data['provider'] = self.context['request'].user

        # Ավտոմատ գեներացնում ենք Slug-ը
        if not validated_data.get('slug'):
            base_slug = slugify(validated_data['title'])
            validated_data['slug'] = f"{base_slug}-{uuid.uuid4().hex[:8]}"

        service = Service.objects.create(**validated_data)
        service.event_types.set(event_types)

        for idx, image in enumerate(uploaded_images):
            ServiceImage.objects.create(service=service, image=image, order=idx)

        return service

    def update(self, instance, validated_data):
        event_types = validated_data.pop('event_types', None)
        uploaded_images = validated_data.pop('uploaded_images', [])

        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        if event_types is not None:
            instance.event_types.set(event_types)

        if uploaded_images:
            current_max_order = instance.images.count()
            for idx, image in enumerate(uploaded_images):
                ServiceImage.objects.create(
                    service=instance,
                    image=image,
                    order=current_max_order + idx
                )
        return instance

class FavoriteSerializer(serializers.ModelSerializer):
    service = ServiceListSerializer(read_only=True)
    service_id = serializers.PrimaryKeyRelatedField(
        queryset=Service.objects.all(),
        write_only=True,
        source='service'
    )

    class Meta:
        model = Favorite
        fields = ['id', 'service', 'service_id', 'created_at']
        read_only_fields = ['id', 'created_at']

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)