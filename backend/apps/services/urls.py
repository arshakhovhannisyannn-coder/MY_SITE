from django.urls import path
from .views import (
    EventTypeListView, ServiceCategoryListView, ServiceListCreateView,
    ServiceDetailView, MyServicesView, ServiceAvailabilityView,
    FavoriteListCreateView, FavoriteDeleteView, toggle_favorite
)

urlpatterns = [
    path('event-types/', EventTypeListView.as_view(), name='event_types'),
    path('categories/', ServiceCategoryListView.as_view(), name='categories'),
    path('', ServiceListCreateView.as_view(), name='service_list_create'),
    path('my-services/', MyServicesView.as_view(), name='my_services'),
    path('<slug:slug>/', ServiceDetailView.as_view(), name='service_detail'),
    path('<int:service_id>/availability/', ServiceAvailabilityView.as_view(), name='service_availability'),
    path('<int:service_id>/toggle-favorite/', toggle_favorite, name='toggle_favorite'),

    # Favorites
    path('favorites/', FavoriteListCreateView.as_view(), name='favorites'),
    path('favorites/<int:pk>/', FavoriteDeleteView.as_view(), name='favorite_delete'),
]
