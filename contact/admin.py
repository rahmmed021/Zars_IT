from django.contrib import admin
from contact.models import ContactMessage, QuoteRequest


def mark_read(modeladmin, request, queryset):
    queryset.update(is_read=True)
mark_read.short_description = "Mark selected messages as read"


def mark_unread(modeladmin, request, queryset):
    queryset.update(is_read=False)
mark_unread.short_description = "Mark selected messages as unread"


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'service_interested', 'subject', 'submitted_date', 'is_read')
    list_editable = ('is_read',)
    list_filter = ('is_read', 'service_interested', 'submitted_date')
    search_fields = ('name', 'email', 'phone', 'subject', 'message')
    readonly_fields = ('name', 'email', 'phone', 'service_interested', 'subject', 'message', 'submitted_date')
    date_hierarchy = 'submitted_date'
    actions = [mark_read, mark_unread]
    list_per_page = 25
    fieldsets = (
        ('Sender', {'fields': ('name', 'email', 'phone', 'service_interested')}),
        ('Message', {'fields': ('subject', 'message')}),
        ('Inbox Status', {'fields': ('submitted_date', 'is_read')}),
    )

    # Disable add permission since messages come from website visitors
    def has_add_permission(self, request):
        return False


@admin.register(QuoteRequest)
class QuoteRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'company_name', 'service_required', 'estimated_budget', 'status', 'submitted_date')
    list_editable = ('status',)
    list_filter = ('status', 'estimated_budget', 'service_required', 'submitted_date')
    search_fields = ('name', 'email', 'phone', 'company_name', 'project_details')
    readonly_fields = ('name', 'email', 'phone', 'company_name', 'service_required', 'estimated_budget', 'project_details', 'preferred_deadline', 'submitted_date')
    date_hierarchy = 'submitted_date'
    list_per_page = 25
    fieldsets = (
        ('Requester', {'fields': ('name', 'email', 'phone', 'company_name')}),
        ('Project Request', {'fields': ('service_required', 'estimated_budget', 'project_details', 'preferred_deadline')}),
        ('Workflow', {'fields': ('submitted_date', 'status')}),
    )

    # Disable add permission
    def has_add_permission(self, request):
        return False
