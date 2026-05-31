from django.contrib import admin
from .models import FormDefinition
from django.urls import reverse
from django.utils.html import format_html
# Register your models here.
@admin.register(FormDefinition)
class FromDefinitionAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'open_form_builder','created_at', 'updated_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('title', 'description')
    
    exclude = ('schema_json',)
    
    def save_model(self, request, obj, form, change):
        if not change or not obj.schema_json:
            # Khởi tạo cấu trúc form trống chuẩn của Form.io
            obj.schema_json = {"components": []}
        super().save_model(request, obj, form, change)

    def open_form_builder(self, obj):
        if obj.id:
            url = reverse('form_builder', args=[obj.id])
            # ĐÃ SỬA: Thêm dấu nháy kép " vào sau cặp dấu ngoặc nhọn {}
            return format_html('<a class="button" href="{}">Design Form</a>', url)
        return "Save Form before Design"

    
    open_form_builder.short_description = "Design Form "