from django.db import migrations
from core.uzbek_alphabet import to_new_uzbek_alphabet


MODEL_UZ_FIELDS = {
    'NewsCategory': ['name'],
    'News': ['title', 'content'],
    'Course': ['title', 'duration', 'description'],
    'Teacher': ['full_name', 'region', 'position', 'degree', 'title', 'awards', 'biography'],
    'Personnel': ['full_name', 'region', 'position', 'reception_hours', 'duties', 'biography'],
    'Document': ['title'],
    'JournalSettings': ['title', 'description', 'editorial_board', 'public_council'],
    'InternationalSettings': ['title', 'description'],
    'InternationalPartner': ['name', 'country', 'description'],
    'InternationalProject': ['title', 'country', 'description'],
    'InternationalMedia': ['title', 'description'],
    'Department': ['name', 'description', 'tasks', 'detail_text'],
    'DepartmentTask': ['title', 'description'],
    'DepartmentPost': ['title', 'content'],
    'Pedagogue': ['full_name', 'position', 'bio'],
    'PedagogueProject': ['title', 'description'],
    'AntiCorruptionContent': ['title', 'subtitle', 'intro_text', 'trust_description'],
    'AntiCorruptionDocument': ['title', 'description', 'full_text'],
    'AntiCorruptionPost': ['title', 'content'],
    'AppContent': [
        'about_title', 'about_text', 'mission', 'vision', 'history',
        'structure_title', 'structure_text', 'address', 'working_hours',
    ],
    'Statistics': [
        'section_badge', 'section_title', 'card1_badge', 'card1_title', 'card1_summary',
        'mo_total_label', 'mo_higher_edu_label', 'mo_culture_ministry_label',
        'mo_art_academy_label', 'mo_short_courses_label', 'qt_total_label',
        'qt_painting_label', 'qt_embroidery_label', 'qt_gold_embroidery_label',
        'card2_badge', 'card2_title', 'card2_summary', 'intl_countries_label',
        'intl_countries_list', 'intl_organizations_label', 'intl_organizations_list',
        'intl_projects_label', 'intl_projects_list',
    ],
    'Survey': ['title', 'description', 'footer_note'],
    'SurveyQuestion': ['section_title', 'text', 'placeholder'],
}


def convert_uzbek_fields(apps, schema_editor):
    for model_name, fields in MODEL_UZ_FIELDS.items():
        try:
            Model = apps.get_model('core', model_name)
        except LookupError:
            continue
        existing_fields = {f.name for f in Model._meta.get_fields()}
        target_fields = [f for f in fields if f in existing_fields]
        for obj in Model.objects.all():
            changed_fields = []
            for field_name in target_fields:
                val = getattr(obj, field_name, None)
                if isinstance(val, str) and val:
                    new_val = to_new_uzbek_alphabet(val)
                    if new_val != val:
                        setattr(obj, field_name, new_val)
                        changed_fields.append(field_name)
            if model_name == 'SurveyQuestion' and 'options' in existing_fields:
                opts = getattr(obj, 'options', None)
                if isinstance(opts, list):
                    new_opts = [
                        to_new_uzbek_alphabet(item) if isinstance(item, str) else item
                        for item in opts
                    ]
                    if new_opts != opts:
                        obj.options = new_opts
                        changed_fields.append('options')
            if changed_fields:
                obj.save(update_fields=changed_fields)


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0038_seed_initial_listener_survey'),
    ]

    operations = [
        migrations.RunPython(convert_uzbek_fields, migrations.RunPython.noop),
    ]
