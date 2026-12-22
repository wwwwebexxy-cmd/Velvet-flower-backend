from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("myapp", "0039_product_homepage_section"),
    ]

    operations = [
        migrations.AlterField(
            model_name="product",
            name="homepage_section",
            field=models.CharField(blank=True, default="", max_length=32),
        ),
    ]
