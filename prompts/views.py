from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Prompt

# ✅ GET all + POST
@api_view(['GET', 'POST'])
def prompt_list(request):
    if request.method == 'GET':
        prompts = Prompt.objects.all().values()
        return Response(list(prompts))

    if request.method == 'POST':
        data = request.data
        prompt = Prompt.objects.create(
            title=data['title'],
            content=data['content'],
            complexity=data['complexity']
        )
        return Response({"message": "Created"})


# ✅ GET single prompt (DETAIL PAGE)
@api_view(['GET'])
def prompt_detail(request, id):
    try:
        prompt = Prompt.objects.get(id=id)
        return Response({
            "id": prompt.id,
            "title": prompt.title,
            "content": prompt.content,
            "complexity": prompt.complexity
        })
    except Prompt.DoesNotExist:
        return Response({"error": "Not found"}, status=404)