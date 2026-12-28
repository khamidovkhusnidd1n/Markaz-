import threading
import logging
from django.apps import apps
from django.contrib.auth.models import Group, Permission
from django.db.models.signals import post_migrate, post_save, post_delete, pre_save
from django.dispatch import receiver
from django.core.cache import caches

logger = logging.getLogger(__name__)

@receiver(post_migrate)
def ensure_content_administrator_group(sender, **kwargs):
    """Create a reusable admin role with full permissions after migrations."""
    if sender.name != 'core':
        return
    group, _ = Group.objects.get_or_create(name='Content Administrator')
    core_models = apps.get_app_config('core').get_models()
    permissions = Permission.objects.filter(content_type__app_label='core')
    permissions = permissions | Permission.objects.filter(codename__in=['view_logentry'])
    for model in core_models:
        permissions = permissions | Permission.objects.filter(
            content_type__app_label=model._meta.app_label,
            content_type__model=model._meta.model_name,
        )
    group.permissions.set(permissions.distinct())


@receiver([post_save, post_delete])
def clear_cache_on_content_update(sender, **kwargs):
    """
    Clear all API caches (including get_all_data) whenever any content is added/edited in Admin.
    Ensures that uploaded news, images, courses, etc. appear instantly on the main website.
    """
    # Only listen to models in core app
    app_label = getattr(sender._meta, 'app_label', '')
    if app_label != 'core':
        return

    # Avoid clearing on non-content logging models if any
    model_name = getattr(sender._meta, 'model_name', '').lower()
    if model_name in ('appeal', 'application'):
        return

    try:
        caches['content'].clear()
        logger.info("Cleared cache due to change in %s", sender.__name__)
    except Exception as e:
        logger.warning("Failed to clear cache on %s change: %s", sender.__name__, e)


def _teacher_stat_flags(position, degree, title, is_active):
    if not is_active:
        return (0, 0, 0, 0, 0)
    combined = f"{position or ''} {degree or ''} {title or ''}".lower()
    is_prof = 1 if ('professor' in combined or 'профессор' in combined) else 0
    is_dotsent = 1 if ('dotsent' in combined or 'доцент' in combined) else 0
    is_acad = 1 if ('akademik' in combined or 'академик' in combined) else 0
    has_degree = 1 if (
        is_prof or is_dotsent or is_acad or any(
            kw in combined for kw in ('phd', 'dsc', 'doktor', 'доктор', 'nomzod', 'кандидат')
        )
    ) else 0
    return (1, is_prof, is_dotsent, is_acad, has_degree)


def _apply_teacher_stats_delta(deltas):
    if not any(deltas):
        return
    from .models import Statistics

    stats = Statistics.get_instance()
    d_total, d_prof, d_dotsent, d_acad, d_degreed = deltas
    old_total = int(stats.total_pedagogs or 0)
    old_potential = int(stats.potential or 0)
    old_degreed = round(old_total * old_potential / 100) if old_total > 0 else 0

    new_total = max(0, old_total + d_total)
    new_degreed = max(0, old_degreed + d_degreed)

    stats.total_pedagogs = new_total
    stats.professors = max(0, int(stats.professors or 0) + d_prof)
    stats.dotsents = max(0, int(stats.dotsents or 0) + d_dotsent)
    stats.academics = max(0, int(stats.academics or 0) + d_acad)
    stats.potential = min(100, max(0, round(new_degreed * 100 / new_total))) if new_total > 0 else 0
    stats.save()


@receiver(pre_save)
def capture_teacher_stats_before_save(sender, instance, **kwargs):
    if getattr(sender._meta, 'model_name', '') != 'teacher' or getattr(sender._meta, 'app_label', '') != 'core':
        return
    if instance.pk:
        old_row = sender.objects.filter(pk=instance.pk).values('position', 'degree', 'title', 'is_active').first()
        if old_row:
            instance._old_stat_flags = _teacher_stat_flags(
                old_row['position'], old_row['degree'], old_row['title'], old_row['is_active']
            )
            return
    instance._old_stat_flags = (0, 0, 0, 0, 0)


@receiver(post_save)
def sync_statistics_on_teacher_save(sender, instance, **kwargs):
    if kwargs.get('raw'):
        return
    if getattr(sender._meta, 'model_name', '') != 'teacher' or getattr(sender._meta, 'app_label', '') != 'core':
        return
    old_flags = getattr(instance, '_old_stat_flags', (0, 0, 0, 0, 0))
    new_flags = _teacher_stat_flags(instance.position, instance.degree, instance.title, instance.is_active)
    deltas = tuple(n - o for n, o in zip(new_flags, old_flags))
    _apply_teacher_stats_delta(deltas)


@receiver(post_delete)
def sync_statistics_on_teacher_delete(sender, instance, **kwargs):
    if getattr(sender._meta, 'model_name', '') != 'teacher' or getattr(sender._meta, 'app_label', '') != 'core':
        return
    old_flags = _teacher_stat_flags(instance.position, instance.degree, instance.title, instance.is_active)
    deltas = tuple(-o for o in old_flags)
    _apply_teacher_stats_delta(deltas)


