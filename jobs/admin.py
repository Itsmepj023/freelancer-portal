from django.contrib import admin
from .models import Job, Application


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'posted_by', 'category', 'budget', 'status', 'created_at')
    list_filter = ('status', 'category', 'created_at')
    search_fields = ('title', 'description', 'requirements')
    date_hierarchy = 'created_at'
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('applicant', 'job', 'proposed_rate', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('applicant__username', 'job__title', 'cover_letter')
    date_hierarchy = 'created_at'
    readonly_fields = ('created_at', 'updated_at')
    
    actions = ['accept_applications', 'reject_applications']
    
    def accept_applications(self, request, queryset):
        queryset.update(status='accepted')
        self.message_user(request, f'{queryset.count()} applications accepted.')
    accept_applications.short_description = 'Accept selected applications'
    
    def reject_applications(self, request, queryset):
        queryset.update(status='rejected')
        self.message_user(request, f'{queryset.count()} applications rejected.')
    reject_applications.short_description = 'Reject selected applications'