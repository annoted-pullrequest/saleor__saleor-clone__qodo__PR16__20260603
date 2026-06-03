from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("csv", "0004_auto_20210709_1043"),
    ]

    operations = [
        migrations.AddField(
            model_name="exportfile",
            name="expires_at",
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name="exportfile",
            name="file_size",
            field=models.PositiveBigIntegerField(blank=True, null=True),
        ),
    ]
