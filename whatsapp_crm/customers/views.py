from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db.models import Count, Q
from django.utils import timezone
from datetime import timedelta, datetime
import json
from .models import Customer
from .forms import CustomerForm, CustomerAdminForm

# ============ PUBLIC CUSTOMER BOOKING PAGE ============
def customer_booking(request):
    """Public page where customers can book tours"""
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('booking_success')
    else:
        form = CustomerForm()
    
    return render(request, 'customers/customer_booking.html', {'form': form})

def booking_success(request):
    """Success page after customer submits booking"""
    return render(request, 'customers/booking_success.html')

def tours(request):
    """View all available tour packages"""
    return render(request, 'customers/tours.html')

# ============ ADMIN DASHBOARD ============
@login_required
def md_dashboard_verify(request):
    """Password verification page for dashboard access"""
    if request.method == 'POST':
        password = request.POST.get('password', '')
        if password == '12345678':
            request.session['dashboard_verified'] = True
            return redirect('md_dashboard')
        else:
            return render(request, 'customers/md_dashboard_verify.html', {'error': 'Incorrect password'})
    
    return render(request, 'customers/md_dashboard_verify.html')

@login_required
def md_dashboard(request):
    """Admin dashboard with all customer bookings and statistics"""
    if not request.session.get('dashboard_verified'):
        return redirect('md_dashboard_verify')
    
    request.session['dashboard_verified'] = False
    
    # Get all customers
    customers = Customer.objects.all()
    
    # Calculate statistics
    today = timezone.now().date()
    stats = {
        'total': customers.count(),
        'verified': customers.filter(status='Verified').count(),
        'pending': customers.filter(status='Pending').count(),
        'cancelled': customers.filter(status='Cancelled').count(),
        'today_bookings': customers.filter(created_at__date=today).count(),
    }
    
    # Filter by status
    filter_status = request.GET.get('status', 'all')
    if filter_status != 'all':
        customers = customers.filter(status=filter_status)
    
    # Chart data for verified customers by date
    last_7_days = timezone.now() - timedelta(days=7)
    daily_verified = []
    dates_labels = []
    
    for i in range(7, 0, -1):
        check_date = timezone.now().date() - timedelta(days=i)
        count = Customer.objects.filter(
            status='Verified',
            created_at__date=check_date
        ).count()
        daily_verified.append(count)
        dates_labels.append(check_date.strftime('%b %d'))
    
    # Monthly statistics
    monthly_verified = customers.filter(
        status='Verified',
        created_at__month=timezone.now().month,
        created_at__year=timezone.now().year
    ).count()
    
    monthly_pending = customers.filter(
        status='Pending',
        created_at__month=timezone.now().month,
        created_at__year=timezone.now().year
    ).count()
    
    monthly_cancelled = customers.filter(
        status='Cancelled',
        created_at__month=timezone.now().month,
        created_at__year=timezone.now().year
    ).count()
    
    context = {
        'customers': customers,
        'stats': stats,
        'filter_status': filter_status,
        'daily_verified': json.dumps(daily_verified),
        'dates_labels': json.dumps(dates_labels),
        'monthly_verified': monthly_verified,
        'monthly_pending': monthly_pending,
        'monthly_cancelled': monthly_cancelled,
    }
    
    return render(request, 'customers/dashboard.html', context)

# ============ CUSTOMER CRUD OPERATIONS ============
@login_required
def edit_customer(request, id):
    """Edit customer details (admin only)"""
    customer = get_object_or_404(Customer, id=id)
    
    if request.method == 'POST':
        form = CustomerAdminForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            return redirect('md_dashboard')
    else:
        form = CustomerAdminForm(instance=customer)
    
    return render(request, 'customers/edit_customer.html', {
        'form': form,
        'customer': customer
    })

@login_required
def delete_customer(request, id):
    """Delete customer"""
    customer = get_object_or_404(Customer, id=id)
    
    if request.method == 'POST':
        customer.delete()
        return redirect('md_dashboard')
    
    return render(request, 'customers/confirm_delete.html', {'customer': customer})

@login_required
def toggle_status(request, id):
    """Toggle customer status via AJAX"""
    if request.method == 'POST':
        customer = get_object_or_404(Customer, id=id)
        new_status = request.POST.get('status')
        
        if new_status in ['Pending', 'Verified', 'Cancelled']:
            customer.status = new_status
            customer.save()
            return JsonResponse({'success': True, 'new_status': customer.get_status_display()})
    
    return JsonResponse({'success': False}, status=400)

@login_required
def add_note(request, id):
    """Add or update customer note via AJAX"""
    if request.method == 'POST':
        customer = get_object_or_404(Customer, id=id)
        note = request.POST.get('note', '')
        customer.notes = note
        customer.save()
        return JsonResponse({'success': True})
    
    return JsonResponse({'success': False}, status=400)

# ============ HOME PAGE ============
def home(request):
    """Home page: require login first and send authenticated users to dashboard."""
    if not request.user.is_authenticated:
        return redirect('login')
    return redirect('md_dashboard')
