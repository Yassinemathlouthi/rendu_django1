from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('AccountApp', '0001_initial'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='doctor',
            options={'verbose_name': 'médecin', 'verbose_name_plural': 'médecins'},
        ),
        migrations.AlterModelOptions(
            name='patient',
            options={'verbose_name': 'patient', 'verbose_name_plural': 'patients'},
        ),
        migrations.AlterModelOptions(
            name='specialty',
            options={'verbose_name': 'spécialité', 'verbose_name_plural': 'spécialités'},
        ),
    ]
