import shutil
from pathlib import Path
from django.conf import settings
import django.core.validators
from django.db import migrations, models
import core.models
import core.storage
import core.validators


def relocate_existing_applicant_files(apps, schema_editor):
    """Move any existing uploads/application/* files out of public MEDIA_ROOT into PRIVATE_MEDIA_ROOT."""
    public_dir = Path(settings.MEDIA_ROOT) / 'uploads' / 'application'
    private_root = Path(getattr(settings, 'PRIVATE_MEDIA_ROOT', settings.BASE_DIR / 'private_media'))
    private_dir = private_root / 'uploads' / 'application'
    if not public_dir.exists() or public_dir.resolve() == private_dir.resolve():
        return
    private_dir.mkdir(parents=True, exist_ok=True)
    for item in public_dir.iterdir():
        if item.is_file() and not item.name.startswith('.'):
            dest = private_dir / item.name
            if not dest.exists():
                shutil.move(str(item), str(dest))


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0040_replace_anticorruption_documents'),
    ]

    operations = [
        migrations.AlterField(
            model_name='application',
            name='diploma_file',
            field=models.FileField(
                blank=True,
                null=True,
                storage=core.storage.PrivateApplicationStorage(),
                upload_to=core.models.generate_unique_filename,
                validators=[
                    django.core.validators.FileExtensionValidator(
                        allowed_extensions=['pdf', 'jpg', 'jpeg', 'png', 'webp', 'heic', 'heif', 'doc', 'docx', 'zip', 'rar']
                    ),
                    core.validators.validate_safe_upload,
                ],
                verbose_name='Diplom nusxasi (PDF / Rasm)',
            ),
        ),
        migrations.AlterField(
            model_name='application',
            name='diploma_supplement_file',
            field=models.FileField(
                blank=True,
                null=True,
                storage=core.storage.PrivateApplicationStorage(),
                upload_to=core.models.generate_unique_filename,
                validators=[
                    django.core.validators.FileExtensionValidator(
                        allowed_extensions=['pdf', 'jpg', 'jpeg', 'png', 'webp', 'heic', 'heif', 'doc', 'docx', 'zip', 'rar']
                    ),
                    core.validators.validate_safe_upload,
                ],
                verbose_name='Diplom ilovasi — fanlar va soatlar (PDF / Rasm)',
            ),
        ),
        migrations.AlterField(
            model_name='application',
            name='portfolio_file',
            field=models.FileField(
                blank=True,
                null=True,
                storage=core.storage.PrivateApplicationStorage(),
                upload_to=core.models.generate_unique_filename,
                validators=[
                    django.core.validators.FileExtensionValidator(
                        allowed_extensions=['pdf', 'jpg', 'jpeg', 'png', 'webp', 'heic', 'heif', 'doc', 'docx', 'zip', 'rar']
                    ),
                    core.validators.validate_safe_upload,
                ],
                verbose_name='Ijodiy portfolio (5–10 ta ijodiy ish, PDF / ZIP / Rasm)',
            ),
        ),
        migrations.RunPython(relocate_existing_applicant_files, migrations.RunPython.noop),
    ]
