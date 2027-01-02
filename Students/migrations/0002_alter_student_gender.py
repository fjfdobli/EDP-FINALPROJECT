from django.db import migrations, models

OLD_TO_NEW = {"M": "Male", "F": "Female"}


def expand_gender_codes(apps, schema_editor):
    Student = apps.get_model("Students", "Student")
    for old, new in OLD_TO_NEW.items():
        Student.objects.filter(gender=old).update(gender=new)


def shorten_gender_names(apps, schema_editor):
    Student = apps.get_model("Students", "Student")
    for old, new in OLD_TO_NEW.items():
        Student.objects.filter(gender=new).update(gender=old)


class Migration(migrations.Migration):

    dependencies = [
        ('Students', '0001_initial'),
    ]

    operations = [
        migrations.AlterField(
            model_name='student',
            name='gender',
            field=models.CharField(choices=[('Male', 'Male'), ('Female', 'Female')], max_length=6),
        ),
        migrations.RunPython(expand_gender_codes, shorten_gender_names),
    ]
