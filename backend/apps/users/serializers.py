from rest_framework import serializers
from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from .models import User, UserProfile, ServiceProviderProfile


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['bio', 'location', 'city', 'state', 'country', 'zip_code', 'avatar', 'date_of_birth']


class ServiceProviderProfileSerializer(serializers.ModelSerializer):
    # Include category info for display
    service_category_name = serializers.CharField(source='service_category.name', read_only=True)
    service_category_id = serializers.IntegerField(source='service_category.id', read_only=True)

    class Meta:
        model = ServiceProviderProfile
        fields = [
            'service_category', 'service_category_id', 'service_category_name',
            'business_name', 'business_description', 'business_email', 'business_phone',
            'business_address', 'city', 'state', 'country', 'zip_code', 'service_areas',
            'business_logo', 'cover_image', 'website', 'facebook', 'instagram', 'twitter',
            'linkedin', 'years_in_business', 'business_license', 'is_verified',
            'average_rating', 'total_reviews', 'total_bookings'
        ]
        read_only_fields = ['is_verified', 'average_rating', 'total_reviews', 'total_bookings']


class UserSerializer(serializers.ModelSerializer):
    profile = UserProfileSerializer(read_only=True)
    provider_profile = ServiceProviderProfileSerializer(read_only=True)
    full_name = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            'id', 'email', 'username', 'first_name', 'last_name', 'full_name',
            'user_type', 'phone', 'is_verified', 'profile', 'provider_profile',
            'created_at'
        ]
        read_only_fields = ['id', 'is_verified', 'created_at']

    def get_full_name(self, obj):
        return obj.get_full_name()


class UserRegistrationSerializer(serializers.ModelSerializer):
    """
    Registration serializer that handles both customers and service providers.

    For Service Providers:
    - service_category (required): ID of the ServiceCategory they belong to
    - business_name (optional): Will default to user's full name if not provided
    - bio (optional): Short description about the provider

    After registration, if user_type='provider':
    1. ServiceProviderProfile is created with the selected category
    2. A Service listing is auto-created and published
    3. Provider appears on Service Listings page under their category
    """
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)
    user_type = serializers.ChoiceField(choices=User.USER_TYPE_CHOICES, default='customer')

    # Provider-specific fields (only required when user_type='provider')
    service_category = serializers.IntegerField(write_only=True, required=False)
    business_name = serializers.CharField(write_only=True, required=False, allow_blank=True)
    bio = serializers.CharField(write_only=True, required=False, allow_blank=True)

    class Meta:
        model = User
        fields = [
            'email', 'username', 'password', 'password2', 'first_name', 'last_name',
            'phone', 'user_type', 'service_category', 'business_name', 'bio'
        ]

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})

        # If registering as provider, service_category is required
        return attrs

    def create(self, validated_data):
        """
        Create user and if provider, create profile + auto-create service listing.
        """
        # Extract provider-specific fields
        validated_data.pop('password2')
        service_category_id = validated_data.pop('service_category', None)
        business_name = validated_data.pop('business_name', '')
        bio = validated_data.pop('bio', '')

        # Create the user
        user = User.objects.create_user(**validated_data)

        # If provider, create ServiceProviderProfile and auto-create Service listing
        if user.user_type == 'provider' and service_category_id:
            self._create_provider_profile_and_service(
                user, service_category_id, business_name, bio
            )

        return user

    def _create_provider_profile_and_service(self, user, category_id, business_name, bio):
        """
        Creates ServiceProviderProfile and auto-creates a published Service listing.

        This connects registration to the service listings page:
        1. Provider profile stores the category link
        2. Service listing is created under that category
        3. Service appears on /services page filtered by category
        """
        from apps.services.models import ServiceCategory, Service
        from django.utils.text import slugify
        import uuid

        category = ServiceCategory.objects.get(id=category_id)

        # Use business_name or default to user's full name
        if not business_name:
            business_name = user.get_full_name() or user.username

        # Create ServiceProviderProfile linked to the category (use get_or_create to avoid duplicates)
        provider_profile, created = ServiceProviderProfile.objects.get_or_create(
            user=user,
            defaults={
                'service_category': category,
                'business_name': business_name,
                'business_description': bio or f"Professional {category.name} services",
                'city': "",  # Can be updated later in profile
                'country': "",
                'service_areas': ""
            }
        )

        # Update if profile already existed
        if not created:
            provider_profile.service_category = category
            provider_profile.business_name = business_name
            provider_profile.business_description = bio or f"Professional {category.name} services"
            provider_profile.save()

        # Auto-create a Service listing (published so it appears on listings page)
        # Only create if no service exists for this provider
        if not Service.objects.filter(provider=user).exists():
            base_slug = slugify(business_name)
            unique_slug = f"{base_slug}-{uuid.uuid4().hex[:8]}"

            Service.objects.create(
                provider=user,
                category=category,
                title=business_name,
                slug=unique_slug,
                description=bio or f"Professional {category.name} services by {business_name}",
                pricing_type='custom',
                base_price=0,  # Provider can update this later
                location="",
                city="",
                country="",
                service_areas="",
                status='published'  # Published so it shows on listings page
            )


class UserLoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')

        if email and password:
            user = authenticate(request=self.context.get('request'), username=email, password=password)

            if not user:
                raise serializers.ValidationError('Invalid email or password.')

            if not user.is_active:
                raise serializers.ValidationError('User account is disabled.')

            attrs['user'] = user
            return attrs
        else:
            raise serializers.ValidationError('Must include "email" and "password".')


class PasswordResetRequestSerializer(serializers.Serializer):
    email = serializers.EmailField()


class PasswordResetConfirmSerializer(serializers.Serializer):
    token = serializers.CharField()
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True)

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        return attrs


class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True, required=True)
    new_password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    new_password2 = serializers.CharField(write_only=True, required=True)

    def validate(self, attrs):
        if attrs['new_password'] != attrs['new_password2']:
            raise serializers.ValidationError({"new_password": "Password fields didn't match."})
        return attrs


class UserProfileUpdateSerializer(serializers.ModelSerializer):
    first_name = serializers.CharField(source='user.first_name')
    last_name = serializers.CharField(source='user.last_name')
    phone = serializers.CharField(source='user.phone', required=False)

    class Meta:
        model = UserProfile
        fields = [
            'first_name', 'last_name', 'phone', 'bio', 'location',
            'city', 'state', 'country', 'zip_code', 'avatar', 'date_of_birth'
        ]

    def update(self, instance, validated_data):
        user_data = validated_data.pop('user', {})
        user = instance.user

        # Update user fields
        user.first_name = user_data.get('first_name', user.first_name)
        user.last_name = user_data.get('last_name', user.last_name)
        user.phone = user_data.get('phone', user.phone)
        user.save()

        # Update profile fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        return instance


class ServiceProviderProfileUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceProviderProfile
        fields = [
            'business_name', 'business_description', 'business_email', 'business_phone',
            'business_address', 'city', 'state', 'country', 'zip_code', 'service_areas',
            'business_logo', 'cover_image', 'website', 'facebook', 'instagram', 'twitter',
            'linkedin', 'years_in_business', 'business_license'
        ]
