import zipfile
import logging
from django.db import models
from django.utils.functional import cached_property

logger = logging.getLogger(__name__)


class Email(models.Model):
    class Meta:
        verbose_name = 'email'
        verbose_name_plural = 'emails'

        # 导出 olm 文件名 + olm 内路径 + message id 应该是唯一
        # 避免重复导入
        unique_together = ('olm_filename', 'olm_item_url', 'message_id')

    def __str__(self):
        return self.subject

    olm_filename = models.CharField(
        verbose_name='olm 文件名',
        max_length=255,
        blank=False,
        db_index=True,
    )

    olm_item_url = models.CharField(
        verbose_name='olm 内路径',
        max_length=256,
        default='',
        blank=False,
        db_index=True,
    )

    message_id = models.CharField(
        verbose_name='message_id',
        max_length=257,
        blank=False,
        db_index=True,
    )

    thread_topic = models.CharField(
        verbose_name='thread_topic',
        max_length=258,
        blank=True,
        db_index=True,
    )

    subject = models.CharField(
        max_length=259,
        blank=True,
    )

    thread_index = models.TextField(
        blank=True,
    )

    received_time = models.DateTimeField(
        null=True,
    )

    sent_time = models.DateTimeField(
        null=True,
    )

    completed_datetime = models.DateTimeField(
        null=True,
    )

    due_datetime = models.DateTimeField(
        null=True,
    )

    start_datetime = models.DateTimeField(
        null=True,
    )

    mod_date = models.DateTimeField(
        null=True,
    )

    reminder_datetime = models.DateTimeField(
        null=True,
    )

    has_html = models.BooleanField(
        null=True,
    )

    body = models.TextField(
        blank=True,
    )

    html_body = models.TextField(
        blank=True,
    )

    references = models.TextField(
        blank=True,
    )

    replyto = models.CharField(
        max_length=261,
        blank=True,
    )

    receive_representing_name = models.CharField(
        max_length=262,
        blank=True,
    )

    calendar_accept_status = models.CharField(
        max_length=263,
        blank=True,
    )

    send_read_receipt = models.CharField(
        max_length=264,
        blank=True,
    )

    mentioned_me = models.BooleanField(
        null=True
    )

    inference_classfication = models.CharField(
        max_length=265,
        blank=True,
    )

    has_richtext = models.BooleanField(
        null=True,
    )

    is_read = models.BooleanField(
        null=True,
    )

    override_encoding = models.BooleanField(
        null=True,
    )

    priority = models.CharField(
        max_length=266,
        blank=True,
    )

    source = models.CharField(
        max_length=267,
        blank=True,
    )

    flag_status = models.CharField(
        max_length=268,
        blank=True,
    )

    was_sent = models.BooleanField(
        null=True,
    )

    calendar_message = models.CharField(
        max_length=269,
        blank=True,
    )

    is_meeting = models.BooleanField(
        null=True,
    )

    is_outgoing = models.BooleanField(
        null=True,
    )

    is_outgoing_meeting_respoonse = models.BooleanField(
        null=True,
    )

    sender_addresses = models.ManyToManyField(
        'Address',
        related_name='sender_address',
    )

    bcc_addresses = models.ManyToManyField(
        'Address',
        related_name='bcc_address',
    )

    replyto_addresses = models.ManyToManyField(
        'Address',
        related_name='replyto_address',
    )

    to_addresses = models.ManyToManyField(
        'Address',
        related_name='to_address',
    )

    from_addresses = models.ManyToManyField(
        'Address',
        related_name='from_address',
    )

    cc_addresses = models.ManyToManyField(
        'Address',
        related_name='cc_address',
    )

    primary_category = models.ForeignKey(
        'Category',
        related_name='primary_category',
        null=True,
        on_delete=models.CASCADE,
    )

    category_list = models.ManyToManyField(
        'Category',
        related_name='category_list',
    )

    meeting_data = models.OneToOneField(
        'Meeting',
        null=True,
        on_delete=models.CASCADE,
    )

    @cached_property
    def dynamic_content(self):
        """
        Dynamically retrieve full email content from OLM file.
        Returns the first email object found in the XML item.
        """
        from outlook.xml_parser import emails
        try:
            with zipfile.ZipFile(self.olm_filename, mode='r', allowZip64=True) as zf:
                with zf.open(self.olm_item_url) as xml_item:
                    _emails = emails.parse(xml_item, silence=True)
                    email_objs = _emails.get_email()
                    if email_objs:
                        return email_objs[0]
        except Exception as e:
            logger.error(f"Failed to dynamically load email content from {self.olm_item_url}: {e}")
        return None

    def get_dynamic_body(self):
        if self.body:
            return self.body
        content = self.dynamic_content
        if content and content.get_OPFMessageCopyBody():
            return content.get_OPFMessageCopyBody().get_valueOf_()
        return ""

    def get_dynamic_html_body(self):
        if self.html_body:
            return self.html_body
        content = self.dynamic_content
        if content and content.get_OPFMessageCopyHTMLBody():
            return content.get_OPFMessageCopyHTMLBody().get_valueOf_()
        return ""
