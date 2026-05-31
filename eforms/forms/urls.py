from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import FormDefinitionViewSet, form_builder_view, get_form_schema, save_form_schema

# Khởi tạo máy tự động sinh đường dẫn API cho React và Admin
router = DefaultRouter()
router.register(r'forms', FormDefinitionViewSet, basename='formdefinition')

urlpatterns = [
    # Tuyến đường 1: Các API tự động do Router sinh ra (Ví dụ: /api/forms/ và /api/forms/1/)
    path('api/', include(router.urls)),

    path('forms/<int:pk>/builder/', form_builder_view, name='form_builder'),
    path('forms/<int:pk>/schema/', get_form_schema, name="get_form_schema"),
    path('forms/<int:pk>/save/', save_form_schema, name="save_form_schema")
]
