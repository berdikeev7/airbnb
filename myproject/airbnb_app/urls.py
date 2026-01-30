from django.urls import path, include
from .views import (UserProfileViewSet, CountryListAPIView, CountryDetailAPIView,
                    CityListAPIView, CityDetailAPIView,
                    RuleListAPIView, RuleDetailAPIView,
                    PropertyListAPIView, PropertyDetailAPIView, PropertyImageViewSet,
                    BookingListAPIView, BookingDetailAPIView, ReviewViewSet,
                    RegisterView, LoginView, LogoutView)
from rest_framework import routers

router = routers.SimpleRouter()
router.register(r'user', UserProfileViewSet)
router.register(r'propertyImage', PropertyImageViewSet)
router.register(r'review', ReviewViewSet)

urlpatterns = [
    path('', include(router.urls)),

path('register', RegisterView.as_view(), name='registrations'),
path('login', LoginView.as_view(), name = 'login'),
path('logout', LogoutView.as_view(), name = 'logout'),

    path('country/', CountryListAPIView.as_view()),
    path('country/<int:pk>/', CountryDetailAPIView.as_view()),
    path('city/', CityListAPIView.as_view()),
    path('city/<int:pk>/', CityDetailAPIView.as_view()),
    path('rule/', RuleListAPIView.as_view()),
    path('rule/<int:pk>/', RuleDetailAPIView.as_view()),
    path('property/', PropertyListAPIView.as_view()),
    path('property/<int:pk>/', PropertyDetailAPIView.as_view()),
    path('booking/', BookingListAPIView.as_view()),
    path('booking/<int:pk>/', BookingDetailAPIView.as_view()),
]