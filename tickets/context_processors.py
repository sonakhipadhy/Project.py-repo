def global_context(request):
    """Provides global site-wide variables to templates."""
    context = {
        'site_title': 'SmartBus Cloud',
        'site_tagline': 'Cloud-Based Bus Ticketing, Payment & Fleet Management System',
    }
    if request.user.is_authenticated:
        context['user_role'] = request.user.role
        context['is_passenger'] = request.user.role == 'PASSENGER'
        context['is_operator'] = request.user.role == 'OPERATOR'
        context['is_admin'] = request.user.role == 'ADMIN' or request.user.is_superuser
    return context
