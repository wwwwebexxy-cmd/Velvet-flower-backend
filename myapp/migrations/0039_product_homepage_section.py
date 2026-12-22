from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("myapp", "0038_customer_email_delivery"),
    ]

    operations = [
        migrations.AddField(
            model_name="product",
            name="homepage_section",
            field=models.CharField(
                blank=True,
                choices=[
                    ("", "Automatic"),
                    ("trending_now", "Trending Now"),
                    ("just_for_you", "Just For You"),
                ],
                default="",
                max_length=20,
            ),
        ),
    ]
