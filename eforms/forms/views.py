from django.shortcuts import render, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from rest_framework import viewsets
from rest_framework.permissions import IsAdminUser
from .models import FormDefinition
from .serializers import FormDefinitionSerializer
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json


class FormDefinitionViewSet(viewsets.ModelViewSet):
    queryset = FormDefinition.objects.all()
    serializer_class = FormDefinitionSerializer
    
    def get_permissions(self):
        if self.action == 'retrieve':
            return []
        
        return [IsAdminUser()]
    
@staff_member_required
def form_builder_view(request, pk):
    form_obj = get_object_or_404(FormDefinition, pk=pk)
    
    context = {
        'forms': form_obj
    }
    return render(request, 'admin/form_builder.html', context)


def get_form_schema(request, pk):
    form_obj = get_object_or_404(FormDefinition, pk=pk)
    return JsonResponse(form_obj.schema_json or {"components": []}, safe=False)

@csrf_exempt
def save_form_schema(request, pk):
    if request.method == 'POST':
        form_obj = get_object_or_404(FormDefinition, pk=pk)
        try:
            data = json.loads(request.body)
            form_obj.schema_json = data.get('schema')
            form_obj.save()
            return JsonResponse({'status': 'success', 'message': 'Đã lưu cấu trúc form!'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Method not allowed'}, status=405)