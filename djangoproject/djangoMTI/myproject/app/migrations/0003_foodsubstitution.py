from django.db import migrations


def add_food_substitutions(apps, schema_editor):
    FoodSubstitution = apps.get_model('app', 'FoodSubstitution')
    data = [
        {
            "food_name": "Nasi Putih", "food_icon": "🍚",
            "healthy_alternative": "Nasi Merah", "alternative_icon": "🌾",
            "benefit_tag": "tinggi-serat",
            "description": "Nasi merah mengandung serat 3x lebih banyak dan indeks glikemik lebih rendah, cocok untuk penderita diabetes.",
            "calorie_diff": -10, "related_tags": "Nutrisi,Diet,Gula",
        },
        {
            "food_name": "Nasi Putih", "food_icon": "🍚",
            "healthy_alternative": "Shirataki", "alternative_icon": "🍜",
            "benefit_tag": "rendah-kalori",
            "description": "Shirataki hampir nol kalori dan kaya glukomanan, serat larut yang memperlambat pencernaan.",
            "calorie_diff": -130, "related_tags": "Diet,Kalori,Nutrisi",
        },
        {
            "food_name": "Gula Pasir", "food_icon": "🍬",
            "healthy_alternative": "Madu Murni", "alternative_icon": "🍯",
            "benefit_tag": "anti-inflamasi",
            "description": "Madu mengandung antioksidan, antibakteri alami, dan memiliki indeks glikemik lebih rendah dari gula pasir.",
            "calorie_diff": -20, "related_tags": "Gula,Nutrisi,Diet",
        },
        {
            "food_name": "Gula Pasir", "food_icon": "🍬",
            "healthy_alternative": "Stevia", "alternative_icon": "🌿",
            "benefit_tag": "rendah-kalori",
            "description": "Stevia adalah pemanis alami bebas kalori yang 200-300x lebih manis dari gula biasa.",
            "calorie_diff": -400, "related_tags": "Gula,Diet,Diabetes",
        },
        {
            "food_name": "Minyak Goreng", "food_icon": "🫙",
            "healthy_alternative": "Minyak Zaitun", "alternative_icon": "🫒",
            "benefit_tag": "jantung-sehat",
            "description": "Minyak zaitun extra virgin kaya asam lemak omega-9 dan antioksidan polifenol yang baik untuk jantung.",
            "calorie_diff": 0, "related_tags": "Jantung,Lemak,Nutrisi",
        },
        {
            "food_name": "Tepung Terigu", "food_icon": "🌾",
            "healthy_alternative": "Tepung Almond", "alternative_icon": "🥜",
            "benefit_tag": "bebas-gluten",
            "description": "Tepung almond bebas gluten, rendah karbohidrat, dan kaya protein serta lemak sehat.",
            "calorie_diff": 20, "related_tags": "Gluten,Diet,Karbohidrat",
        },
        {
            "food_name": "Susu Full Cream", "food_icon": "🥛",
            "healthy_alternative": "Susu Oat", "alternative_icon": "🌾",
            "benefit_tag": "rendah-lemak",
            "description": "Susu oat bebas laktosa, rendah lemak jenuh, dan mengandung beta-glukan yang baik untuk kolesterol.",
            "calorie_diff": -30, "related_tags": "Lemak,Kolesterol,Nutrisi",
        },
        {
            "food_name": "Keripik Kentang", "food_icon": "🥔",
            "healthy_alternative": "Kacang Almond", "alternative_icon": "🥜",
            "benefit_tag": "tinggi-protein",
            "description": "Kacang almond kaya protein, serat, dan vitamin E. Memberikan rasa kenyang lebih lama.",
            "calorie_diff": -50, "related_tags": "Snack,Protein,Diet",
        },
        {
            "food_name": "Mayonaise", "food_icon": "🫙",
            "healthy_alternative": "Alpukat / Guacamole", "alternative_icon": "🥑",
            "benefit_tag": "jantung-sehat",
            "description": "Alpukat mengandung lemak tak jenuh tunggal yang baik untuk jantung dan kaya kalium.",
            "calorie_diff": -120, "related_tags": "Lemak,Jantung,Nutrisi",
        },
        {
            "food_name": "Es Krim", "food_icon": "🍦",
            "healthy_alternative": "Frozen Yogurt", "alternative_icon": "🍧",
            "benefit_tag": "rendah-kalori",
            "description": "Frozen yogurt mengandung probiotik untuk kesehatan pencernaan dengan kalori jauh lebih rendah.",
            "calorie_diff": -100, "related_tags": "Kalori,Diet,Pencernaan",
        },
        {
            "food_name": "Minuman Bersoda", "food_icon": "🥤",
            "healthy_alternative": "Air Infused Lemon", "alternative_icon": "🍋",
            "benefit_tag": "tinggi-vitamin",
            "description": "Air lemon kaya vitamin C, membantu detoks, dan memiliki nol kalori tambahan.",
            "calorie_diff": -140, "related_tags": "Gula,Vitamin,Hidrasi",
        },
        {
            "food_name": "Mentega", "food_icon": "🧈",
            "healthy_alternative": "Minyak Kelapa Murni", "alternative_icon": "🥥",
            "benefit_tag": "anti-inflamasi",
            "description": "Minyak kelapa murni (VCO) mengandung MCT yang mudah dibakar tubuh dan bersifat anti-inflamasi.",
            "calorie_diff": -10, "related_tags": "Lemak,Jantung,Diet",
        },
    ]
    for item in data:
        FoodSubstitution.objects.create(**item)


def remove_food_substitutions(apps, schema_editor):
    FoodSubstitution = apps.get_model('app', 'FoodSubstitution')
    FoodSubstitution.objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [
        ('app', '0001_initial'),  # sesuaikan dengan migration terakhir kamu
    ]
    operations = [
        migrations.RunPython(add_food_substitutions, remove_food_substitutions),
    ]