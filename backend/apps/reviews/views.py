from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend

from .models import Review, ReviewHelpful
from .serializers import (
    ReviewListSerializer, ReviewDetailSerializer, ReviewCreateSerializer,
    ReviewUpdateSerializer, ReviewResponseSerializer, ReviewHelpfulSerializer
)


class ReviewListCreateView(generics.ListCreateAPIView):
    """
    GET /api/reviews/ - List reviews (filter by service)
    POST /api/reviews/ - Create review
    """
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['service', 'rating', 'is_verified']

    def get_permissions(self):
        if self.request.method == 'POST':
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]

    def get_queryset(self):
        return Review.objects.filter(is_verified=True).select_related(
            'customer', 'provider', 'service', 'booking'
        ).prefetch_related('images')

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return ReviewCreateSerializer
        return ReviewListSerializer


class ReviewDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET/PUT/DELETE /api/reviews/<id>/
    """
    queryset = Review.objects.all()
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return ReviewUpdateSerializer
        return ReviewDetailSerializer

    def get_object(self):
        obj = super().get_object()

        # Only review author can update/delete
        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            if obj.customer != self.request.user:
                from rest_framework.exceptions import PermissionDenied
                raise PermissionDenied("You don't have permission to modify this review.")

        return obj


class MyReviewsView(generics.ListAPIView):
    """GET /api/reviews/my-reviews/ - Current user's reviews"""
    serializer_class = ReviewListSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Review.objects.filter(customer=self.request.user).select_related(
            'service', 'provider', 'booking'
        )


class ServiceReviewsView(generics.ListAPIView):
    """GET /api/reviews/service/<service_id>/ - Reviews for a service"""
    serializer_class = ReviewListSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        service_id = self.kwargs.get('service_id')
        return Review.objects.filter(
            service_id=service_id,
            is_verified=True
        ).select_related('customer', 'service').prefetch_related('images')


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def add_review_response(request, review_id):
    """POST /api/reviews/<id>/response/ - Provider response to review"""
    try:
        review = Review.objects.get(id=review_id)
    except Review.DoesNotExist:
        return Response({'error': 'Review not found'}, status=status.HTTP_404_NOT_FOUND)

    # Only the provider can respond
    if review.provider != request.user:
        return Response({
            'error': 'Only the service provider can respond to this review'
        }, status=status.HTTP_403_FORBIDDEN)

    serializer = ReviewResponseSerializer(review, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(ReviewDetailSerializer(review).data)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def mark_review_helpful(request, review_id):
    """POST /api/reviews/<id>/helpful/ - Mark review as helpful/unhelpful"""
    try:
        review = Review.objects.get(id=review_id)
    except Review.DoesNotExist:
        return Response({'error': 'Review not found'}, status=status.HTTP_404_NOT_FOUND)

    vote = request.data.get('vote')
    if vote not in ['helpful', 'unhelpful']:
        return Response({
            'error': 'Vote must be "helpful" or "unhelpful"'
        }, status=status.HTTP_400_BAD_REQUEST)

    serializer = ReviewHelpfulSerializer(
        data={'review': review.id, 'vote': vote},
        context={'request': request}
    )

    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'Vote recorded', 'vote': vote})

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
