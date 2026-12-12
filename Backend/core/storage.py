import os
from django.conf import settings
from django.core.files.storage import FileSystemStorage
from django.utils.deconstruct import deconstructible


@deconstructible
class PrivateApplicationStorage(FileSystemStorage):
    """
    Stores sensitive applicant uploads (diploma, supplement, portfolio)
    outside public_html (settings.PRIVATE_MEDIA_ROOT) and exposes URLs only
    through the permission-checked Django endpoint /api/application-files/<filename>/.
    """

    def __init__(self, *args, **kwargs):
        kwargs.setdefault('location', str(getattr(settings, 'PRIVATE_MEDIA_ROOT', settings.BASE_DIR / 'private_media')))
        super().__init__(*args, **kwargs)

    @property
    def base_location(self):
        return str(getattr(settings, 'PRIVATE_MEDIA_ROOT', settings.BASE_DIR / 'private_media'))

    @property
    def location(self):
        return os.path.abspath(self.base_location)

    def url(self, name):
        filename = os.path.basename(str(name or ''))
        return f'/api/application-files/{filename}/'
