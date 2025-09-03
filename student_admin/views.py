from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, HttpResponseBadRequest, HttpResponseNotAllowed
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Student
import json

# render the main page
def home(request):
	return render(request, )


# Create Student
@csrf_exempt
@require_http_methods(["POST"])
def create_student(request):
	try:
		data = json.loads(request.body)
		student = Student.objects.create(
			full_name=data["full_name"],
			email=data["email"],
			date_of_birth=data["date_of_birth"],
			address=data["address"],
			phone_number=data["phone_number"],
			level=data["level"],
			programme=data["programme"]
		)
		return JsonResponse({"id": student.id, "full_name": student.full_name}, status=201)
	except Exception as e:
		return HttpResponseBadRequest(str(e))

# Read Student (List)
@require_http_methods(["GET"])
def list_students(request):
	students = Student.objects.all().values()
	return JsonResponse(list(students), safe=False)

# Read Student (Detail)
@require_http_methods(["GET"])
def get_student(request, student_id):
	student = get_object_or_404(Student, id=student_id)
	return JsonResponse({
		"id": student.id,
		"full_name": student.full_name,
		"email": student.email,
		"date_of_birth": str(student.date_of_birth),
		"address": student.address,
		"phone_number": student.phone_number,
		"level": student.level,
		"programme": student.programme
	})

# Update Student
@csrf_exempt
@require_http_methods(["PUT"])
def update_student(request, student_id):
	student = get_object_or_404(Student, id=student_id)
	try:
		data = json.loads(request.body)
		for field in ["full_name", "email", "date_of_birth", "address", "phone_number", "level", "programme"]:
			if field in data:
				setattr(student, field, data[field])
		student.save()
		return JsonResponse({"id": student.id, "full_name": student.full_name})
	except Exception as e:
		return HttpResponseBadRequest(str(e))

# Delete Student
@csrf_exempt
@require_http_methods(["DELETE"])
def delete_student(request, student_id):
	student = get_object_or_404(Student, id=student_id)
	student.delete()
	return JsonResponse({"deleted": True})