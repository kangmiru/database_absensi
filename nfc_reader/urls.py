from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import *

router = DefaultRouter()
router.register(r'users', UserView, basename='user')
router.register(r'roles', RoleView, basename='role')
router.register(r'user_role', UserRoleView, basename='user_role')
router.register(r'nfc', NfcCardView, basename='nfc')
router.register(r'attendances', AttendanceViews, basename='attendance')

urlpatterns = [
    path('', include(router.urls))
]