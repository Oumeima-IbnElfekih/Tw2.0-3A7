from django.contrib import admin
from .models import Appointement
from AccountApp.models import Doctor
# Register your models here.
@admin.action(description="make them confirmed")
def confirmed_appointement(model,req,queryset):
    queryset.update(status="CONFIRMED")
#@admin.register(Appointement)
class AppointementAdminPers(admin.ModelAdmin):
   # inlines=[DoctorPerso,]
    actions=[confirmed_appointement]
    list_display =('reason','status','duration_minutes','appointment_date')
    list_filter=('status','appointment_date')
    list_editable=('status',)
    search_fields= ('status','reason')
    list_per_page =2
    ordering=('-appointment_date',)
    fieldsets = (
        ('Description', {
            'fields' : ('reason','status','prescription')
        }),
        ('Date + duration', {
            'fields' : ('appointment_date','duration_minutes')
        }),
        ('Patients/Doctors', {
                'fields' : ('patient','doctor')
        }),
         ('Panification', {
                        'fields' : ('created_at','update_at')
                }),
    )
    readonly_fields =('created_at','update_at')
admin.site.register(Appointement,AppointementAdminPers)