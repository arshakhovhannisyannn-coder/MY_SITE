from django.urls import path
from .views import (
    ReviewListCreateView, ReviewDetailView, MyReviewsView,
    ServiceReviewsView, add_review_response, mark_review_helpful
)

urlpatterns = [
    path('', ReviewListCreateView.as_view(), name='review_list_create'),
    path('<int:pk>/', ReviewDetailView.as_view(), name='review_detail'),
    path('my-reviews/', MyReviewsView.as_view(), name='my_reviews'),
    path('service/<int:service_id>/', ServiceReviewsView.as_view(), name='service_reviews'),
    path('<int:review_id>/response/', add_review_response, name='review_response'),
    path('<int:review_id>/helpful/', mark_review_helpful, name='review_helpful'),
]
