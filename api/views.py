# api/views.py
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.files.storage import FileSystemStorage

@csrf_exempt # Disables CSRF protection for this specific view for easy local testing
def upload_file(request):
    if request.method == 'POST':
        # 'file' is the key we will use in our Android app later
        uploaded_file = request.FILES.get('file') 
        
        if uploaded_file:
            # Save the file to the MEDIA_ROOT directory
            fs = FileSystemStorage()
            filename = fs.save(uploaded_file.name, uploaded_file)
            
            return JsonResponse({
                "status": "success",
                "message": f"File saved successfully as {filename}!"
            }, status=200)
            
        return JsonResponse({
            "status": "error",
            "message": "No file detected in the request."
        }, status=400)
        
    return JsonResponse({
        "status": "error", 
        "message": "Only POST requests are allowed."
    }, status=405)