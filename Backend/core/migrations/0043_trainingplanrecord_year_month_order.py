from django.db import migrations, models
from core.training_plan_utils import MONTH_CHOICES, MONTH_LABEL_MAP, parse_year_and_month


def backfill_existing_records(apps, schema_editor):
    TrainingPlanRecord = apps.get_model('core', 'TrainingPlanRecord')
    records = list(TrainingPlanRecord.objects.all().order_by('id'))
    if not records:
        return

    counters = {}
    for rec in records:
        year, month = parse_year_and_month(rec.last_training_date, default_year=rec.plan_year)
        if year and not rec.plan_year:
            rec.plan_year = year
        if month and not rec.plan_month:
            rec.plan_month = month

        key = (rec.plan_year, rec.plan_month)
        counters[key] = counters.get(key, 0) + 1
        rec.order = counters[key]
        rec.is_active = True

        if rec.plan_year and rec.plan_month:
            month_label = MONTH_LABEL_MAP.get(rec.plan_month, rec.plan_month.capitalize())
            rec.last_training_date = f"{rec.plan_year}-yil {month_label}"

    TrainingPlanRecord.objects.bulk_update(
        records,
        ['plan_year', 'plan_month', 'order', 'is_active', 'last_training_date'],
    )


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0042_seed_2027_training_plan'),
    ]

    operations = [
        migrations.AddField(
            model_name='trainingplanrecord',
            name='is_active',
            field=models.BooleanField(default=True, verbose_name="Faol (Saytda ko'rsatish)"),
        ),
        migrations.AddField(
            model_name='trainingplanrecord',
            name='order',
            field=models.PositiveIntegerField(default=0, verbose_name='Tartib'),
        ),
        migrations.AddField(
            model_name='trainingplanrecord',
            name='plan_month',
            field=models.CharField(
                blank=True,
                choices=MONTH_CHOICES,
                db_index=True,
                default='',
                max_length=20,
                verbose_name='Oy',
            ),
        ),
        migrations.AddField(
            model_name='trainingplanrecord',
            name='plan_year',
            field=models.PositiveIntegerField(
                blank=True,
                db_index=True,
                null=True,
                verbose_name='Reja yili',
            ),
        ),
        migrations.AlterModelOptions(
            name='trainingplanrecord',
            options={
                'ordering': ['-plan_year', 'order', 'id'],
                'verbose_name': 'Malaka oshirish rejasi (Tinglovchi)',
                'verbose_name_plural': 'Malaka oshirish rejasi',
            },
        ),
        migrations.RunPython(backfill_existing_records, migrations.RunPython.noop),
    ]
