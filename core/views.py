from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from users.models import Student, User
from centers.models import Group, Course, Center
from finance.models import Payment, Enrollment

from django.db.models import Sum
from datetime import datetime

def dashboard(request):
    total_students = Student.objects.count()
    active_groups = Group.objects.filter(is_active=True).count()
    
    # Simple revenue calculation for current month
    current_month = datetime.now().strftime("%B %Y")
    monthly_revenue = Payment.objects.filter(date_paid__month=datetime.now().month, date_paid__year=datetime.now().year).aggregate(Sum('amount'))['amount__sum'] or 0

    
    # Debtors: students with status active but having debt in payments or no payment for current month
    debtors_count = Enrollment.objects.filter(status='active', payments__debt__gt=0).distinct().count()

    total_courses = Course.objects.count()
    context = {
        'total_students': total_students,
        'active_groups': active_groups,
        'total_courses': total_courses,
        'monthly_revenue': monthly_revenue,
        'debtors_count': debtors_count,
        'current_month': current_month,
    }

    return render(request, 'core/dashboard_new.html', context)

@login_required
def debtors_list(request):
    # Fetch enrollments with debt
    debtors = Enrollment.objects.filter(status='active', payments__debt__gt=0).distinct()
    return render(request, 'core/debtors_list_new.html', {'debtors': debtors})


@login_required
def admin_panel(request):
    courses = Course.objects.all()
    centers = Center.objects.all()
    students = Student.objects.all()
    recent_payments = Payment.objects.order_by('-date_paid')[:10]
    
    context = {
        'courses': courses,
        'centers': centers,
        'students': students,
        'recent_payments': recent_payments,
    }
    return render(request, 'core/admin_panel_new.html', context)


def public_courses(request):
    courses = Course.objects.all()
    return render(request, 'core/courses_list_new.html', {'courses': courses})


def course_registration(request, course_id):
    course = Course.objects.get(id=course_id)
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        
        # 1. Create User if doesn't exist
        user, created = User.objects.get_or_create(
            username=phone,
            defaults={
                'first_name': name,
                'role': 'student',
                'phone': phone
                # note: in a real app, generate a random password or send SMS
            }
        )
        
        # 2. Create Student profile
        student, _ = Student.objects.get_or_create(user=user)
        
        # 3. Find an active group for this course
        group = Group.objects.filter(course=course, is_active=True).first()
        
        if group:
            # 4. Enroll student
            Enrollment.objects.get_or_create(
                student=student,
                group=group,
                defaults={'status': 'active'}
            )
            
        return render(request, 'core/registration_success.html', {'course': course, 'group': group})
    
    return render(request, 'core/course_registration.html', {'course': course})

@login_required
def groups_list(request):
    groups = Group.objects.all()
    return render(request, 'core/groups_list_new.html', {'groups': groups})

@login_required
def students_list(request):
    if request.user.is_staff:
        students = Student.objects.all()
    else:
        students = Student.objects.filter(user=request.user)
    return render(request, 'core/students_list_new.html', {'students': students})

@login_required
def payments_list(request):
    if request.user.is_staff:
        payments = Payment.objects.all().order_by('-date_paid')
    else:
        payments = Payment.objects.filter(enrollment__student__user=request.user).order_by('-date_paid')
    return render(request, 'core/payments_list_new.html', {'payments': payments})
