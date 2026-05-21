from django.db import migrations


def add_initial_tips(apps, schema_editor):
    MedicalTip = apps.get_model('app', 'MedicalTip')
    tips = [
        {
            "title": "Pentingnya Tidur 7-8 Jam Sehari",
            "category": "Gaya Hidup",
            "tag": "Tidur",
            "excerpt": "Tidur yang cukup membantu regenerasi sel, memperkuat imun, dan menjaga kesehatan mental secara optimal.",
            "content": "Tidur yang cukup adalah salah satu pilar utama kesehatan. Selama tidur, tubuh melakukan perbaikan sel, memperkuat sistem kekebalan, dan otak memproses memori. Kurang tidur meningkatkan risiko obesitas, diabetes, dan penyakit jantung.",
            "icon": "🌙", "views": 1240, "likes": 98,
            "source": "Halodoc", "link": "https://www.halodoc.com/artikel/berapa-jam-idealnya-tidur-malam",
        },
        {
            "title": "Minum Air Putih 8 Gelas Per Hari",
            "category": "Nutrisi",
            "tag": "Hidrasi",
            "excerpt": "Hidrasi yang cukup menjaga fungsi organ, memperlancar pencernaan, dan meningkatkan konsentrasi otak.",
            "content": "Air adalah komponen terbesar tubuh manusia (60%). Meminum cukup air membantu mengatur suhu tubuh, melancarkan pencernaan, mengangkut nutrisi, dan membuang racun.",
            "icon": "💧", "views": 980, "likes": 74,
            "source": "Alodokter", "link": "https://www.alodokter.com/memenuhi-kebutuhan-cairan-tubuh",
        },
        {
            "title": "Olahraga 30 Menit Setiap Hari",
            "category": "Kebugaran",
            "tag": "Olahraga",
            "excerpt": "Aktivitas fisik rutin menurunkan risiko penyakit kronis, memperbaiki mood, dan meningkatkan kualitas hidup.",
            "content": "WHO merekomendasikan minimal 150 menit aktivitas fisik sedang per minggu. Olahraga teratur menurunkan tekanan darah, kadar gula darah, risiko kanker, dan depresi.",
            "icon": "🏃", "views": 2100, "likes": 187,
            "source": "WHO", "link": "https://www.who.int/news-room/fact-sheets/detail/physical-activity",
        },
        {
            "title": "Kelola Stres dengan Meditasi",
            "category": "Mental",
            "tag": "Mental",
            "excerpt": "Stres kronis berdampak buruk pada fisik dan mental. Meditasi terbukti efektif menurunkan kortisol.",
            "content": "Stres yang tidak dikelola dapat menyebabkan hipertensi, gangguan tidur, depresi, dan melemahkan imun. Meditasi mindfulness selama 10-20 menit sehari terbukti secara ilmiah mengurangi stres.",
            "icon": "🧘", "views": 1750, "likes": 143,
            "source": "Hello Sehat", "link": "https://hellosehat.com/mental/stres/cara-mengelola-stres/",
        },
        {
            "title": "Konsumsi Sayur dan Buah Setiap Hari",
            "category": "Nutrisi",
            "tag": "Nutrisi",
            "excerpt": "Sayur dan buah kaya serat, vitamin, dan antioksidan yang melindungi tubuh dari berbagai penyakit.",
            "content": "WHO merekomendasikan konsumsi minimal 400 gram buah dan sayuran per hari. Konsumsi tinggi buah dan sayur dikaitkan dengan penurunan risiko penyakit jantung, stroke, kanker, dan diabetes tipe 2.",
            "icon": "🥦", "views": 890, "likes": 66,
            "source": "WHO", "link": "https://www.who.int/news-room/fact-sheets/detail/healthy-diet",
        },
    ]
    for tip in tips:
        MedicalTip.objects.create(**tip)


def remove_initial_tips(apps, schema_editor):
    MedicalTip = apps.get_model('app', 'MedicalTip')
    MedicalTip.objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [
        ('app', '0001_initial'),
    ]
    operations = [
        migrations.RunPython(add_initial_tips, remove_initial_tips),
    ]