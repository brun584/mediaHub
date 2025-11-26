# Generated migration to add updated_at and align model fields

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('media_assets', '0001_initial'),
    ]

    operations = [
        # Add updated_at column
        migrations.AddField(
            model_name='mediaasset',
            name='updated_at',
            field=models.DateTimeField(auto_now=True),
        ),
        # Rename upload_date to views_count if it doesn't exist, or add views_count
        migrations.AddField(
            model_name='mediaasset',
            name='views_count',
            field=models.IntegerField(default=0),
        ),
    ]
