from rest_framework import serializers
from .models import Review, ReviewImage, ReviewHelpful
from apps.bookings.models import Booking


class ReviewImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReviewImage
        fields = ['id', 'image', 'caption', 'created_at']


class ReviewListSerializer(serializers.ModelSerializer):
    """Serializer for listing reviews"""
    customer_name = serializers.CharField(source='customer.get_full_name', read_only=True)
    customer_avatar = serializers.SerializerMethodField()
    service_title = serializers.CharField(source='service.title', read_only=True)
    images = ReviewImageSerializer(many=True, read_only=True)
    has_response = serializers.SerializerMethodField()

    class Meta:
        model = Review
        fields = [
            'id', 'service', 'service_title', 'customer', 'customer_name',
            'customer_avatar', 'rating', 'title', 'comment', 'quality_rating',
            'communication_rating', 'value_rating', 'professionalism_rating',
            'provider_response', 'response_date', 'helpful_count', 'unhelpful_count',
            'images', 'has_response', 'is_verified', 'is_featured', 'created_at'
        ]

    def get_customer_avatar(self, obj):
        if hasattr(obj.customer, 'profile') and obj.customer.profile.avatar:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.customer.profile.avatar.url)
        return None

    def get_has_response(self, obj):
        return bool(obj.provider_response)


class ReviewDetailSerializer(serializers.ModelSerializer):
    """Serializer for review detail view"""
    customer_name = serializers.CharField(source='customer.get_full_name', read_only=True)
    customer_avatar = serializers.SerializerMethodField()
    provider_name = serializers.CharField(source='provider.get_full_name', read_only=True)
    service_title = serializers.CharField(source='service.title', read_only=True)
    images = ReviewImageSerializer(many=True, read_only=True)
    user_vote = serializers.SerializerMethodField()

    class Meta:
        model = Review
        fields = [
            'id', 'service', 'service_title', 'booking', 'customer', 'customer_name',
            'customer_avatar', 'provider', 'provider_name', 'rating', 'title', 'comment',
            'quality_rating', 'communication_rating', 'value_rating', 'professionalism_rating',
            'provider_response', 'response_date', 'helpful_count', 'unhelpful_count',
            'images', 'user_vote', 'is_verified', 'is_featured', 'created_at', 'updated_at'
        ]

    def get_customer_avatar(self, obj):
        if hasattr(obj.customer, 'profile') and obj.customer.profile.avatar:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.customer.profile.avatar.url)
        return None

    def get_user_vote(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            vote = ReviewHelpful.objects.filter(review=obj, user=request.user).first()
            return vote.vote if vote else None
        return None


class ReviewCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating reviews"""
    booking_id = serializers.PrimaryKeyRelatedField(
        queryset=Booking.objects.all(),
        write_only=True,
        source='booking'
    )
    uploaded_images = serializers.ListField(
        child=serializers.ImageField(),
        write_only=True,
        required=False
    )

    class Meta:
        model = Review
        fields = [
            'booking_id', 'rating', 'title', 'comment', 'quality_rating',
            'communication_rating', 'value_rating', 'professionalism_rating',
            'uploaded_images'
        ]

    def validate_booking_id(self, value):
        """Validate booking belongs to user and can be reviewed"""
        request = self.context.get('request')

        if value.customer != request.user:
            raise serializers.ValidationError("You can only review your own bookings.")

        if not value.can_be_reviewed():
            raise serializers.ValidationError("This booking cannot be reviewed yet.")

        if hasattr(value, 'review'):
            raise serializers.ValidationError("You have already reviewed this booking.")

        return value

    def create(self, validated_data):
        uploaded_images = validated_data.pop('uploaded_images', [])
        booking = validated_data['booking']

        validated_data['customer'] = self.context['request'].user
        validated_data['service'] = booking.service
        validated_data['provider'] = booking.provider

        review = Review.objects.create(**validated_data)

        # Create review images
        for image in uploaded_images:
            ReviewImage.objects.create(review=review, image=image)

        return review


class ReviewUpdateSerializer(serializers.ModelSerializer):
    """Serializer for updating reviews"""
    class Meta:
        model = Review
        fields = [
            'rating', 'title', 'comment', 'quality_rating',
            'communication_rating', 'value_rating', 'professionalism_rating'
        ]


class ReviewResponseSerializer(serializers.Serializer):
    """Serializer for provider response to review"""
    provider_response = serializers.CharField()

    def update(self, instance, validated_data):
        instance.provider_response = validated_data['provider_response']
        from django.utils import timezone
        instance.response_date = timezone.now()
        instance.save()
        return instance


class ReviewHelpfulSerializer(serializers.ModelSerializer):
    """Serializer for marking review as helpful/unhelpful"""
    class Meta:
        model = ReviewHelpful
        fields = ['id', 'review', 'vote', 'created_at']
        read_only_fields = ['id', 'created_at']

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user

        # Update or create vote
        helpful, created = ReviewHelpful.objects.update_or_create(
            review=validated_data['review'],
            user=validated_data['user'],
            defaults={'vote': validated_data['vote']}
        )

        # Update counts on review
        review = validated_data['review']
        review.helpful_count = review.votes.filter(vote='helpful').count()
        review.unhelpful_count = review.votes.filter(vote='unhelpful').count()
        review.save(update_fields=['helpful_count', 'unhelpful_count'])

        return helpful
