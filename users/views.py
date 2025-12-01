from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login, logout, get_user_model

User = get_user_model()

@csrf_exempt
def register(request):
    if request.method == 'POST':
        phone = request.POST.get('phone'); password = request.POST.get('password'); fullname = request.POST.get('fullname','')
        if not phone or not password:
            return JsonResponse({'error':'phone and password required'}, status=400)
        if User.objects.filter(phone=phone).exists():
            return JsonResponse({'error':'phone exists'}, status=400)
        user = User.objects.create_user(phone=phone, password=password, fullname=fullname)
        return JsonResponse({'message':'registered','phone':user.phone})
    return JsonResponse({'error':'POST required'}, status=405)

@csrf_exempt
def login_view(request):
    if request.method == 'POST':
        phone = request.POST.get('phone'); password = request.POST.get('password')
        user = authenticate(request, phone=phone, password=password)
        if user is None:
            return JsonResponse({'error':'invalid'}, status=400)
        login(request, user)
        return JsonResponse({'message':'logged in','phone':user.phone})
    return JsonResponse({'error':'POST required'}, status=405)

def logout_view(request):
    logout(request)
    return JsonResponse({'message':'logged out'})
