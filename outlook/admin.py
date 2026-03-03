from django.contrib import admin
from django.utils.safestring import mark_safe

from .models import Address, Attachment, Email, KosmosError, Meeting


class EmailAdmin(admin.ModelAdmin):
    list_display = ('subject', 'sender_display', 'received_time', 'olm_filename')
    search_fields = ('subject', 'message_id', 'olm_filename')
    readonly_fields = [
        'sender_addresses',
        'bcc_addresses',
        'replyto_addresses',
        'to_addresses',
        'from_addresses',
        'cc_addresses',
        'display_body',
        'display_html_body',
    ]

    def sender_display(self, obj):
        # Just a simple display for the list view
        return obj.receive_representing_name or "Unknown"
    sender_display.short_description = 'Sender'

    def display_body(self, obj):
        return obj.get_dynamic_body()
    display_body.short_description = 'Body (Dynamic)'

    def display_html_body(self, obj):
        return mark_safe(obj.get_dynamic_html_body())
    display_html_body.short_description = 'HTML Body (Dynamic)'


admin.site.register(Email, EmailAdmin)
admin.site.register(Address)
admin.site.register(Attachment)
admin.site.register(KosmosError)
admin.site.register(Meeting)
