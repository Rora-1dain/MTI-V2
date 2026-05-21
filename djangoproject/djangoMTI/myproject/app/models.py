from django.db import models


class MedicalTip(models.Model):
    CATEGORY_CHOICES = [
        ('Gaya Hidup', 'Gaya Hidup'),
        ('Nutrisi', 'Nutrisi'),
        ('Kebugaran', 'Kebugaran'),
        ('Mental', 'Mental'),
        ('Pencegahan', 'Pencegahan'),
        ('Kebersihan', 'Kebersihan'),
        ('Dermatologi', 'Dermatologi'),
    ]

    title     = models.CharField(max_length=200, verbose_name="Judul Artikel")
    category  = models.CharField(max_length=50, choices=CATEGORY_CHOICES, verbose_name="Kategori")
    tag       = models.CharField(max_length=50, verbose_name="Tag")
    excerpt   = models.TextField(verbose_name="Ringkasan")
    content   = models.TextField(verbose_name="Isi Artikel")
    icon      = models.CharField(max_length=10, default="💊", verbose_name="Emoji Icon")
    source    = models.CharField(max_length=100, blank=True, verbose_name="Nama Sumber")
    link      = models.URLField(blank=True, verbose_name="Link Artikel Eksternal")
    views     = models.IntegerField(default=0, verbose_name="Jumlah Views")
    likes     = models.IntegerField(default=0, verbose_name="Jumlah Likes")
    date      = models.DateField(auto_now_add=True, verbose_name="Tanggal Ditambahkan")
    is_active = models.BooleanField(default=True, verbose_name="Aktif/Tampil")

    class Meta:
        ordering = ['-date']
        verbose_name = "Artikel Kesehatan"
        verbose_name_plural = "Artikel Kesehatan"

    def __str__(self):
        return self.title


# ============================================================
#  TABEL PENGGANTI MAKANAN SEHAT
# ============================================================
class FoodSubstitution(models.Model):
    BENEFIT_CHOICES = [
        ('rendah-kalori',   '🔥 Rendah Kalori'),
        ('tinggi-protein',  '💪 Tinggi Protein'),
        ('rendah-gula',     '🍬 Rendah Gula'),
        ('tinggi-serat',    '🌿 Tinggi Serat'),
        ('rendah-lemak',    '🥗 Rendah Lemak'),
        ('bebas-gluten',    '🌾 Bebas Gluten'),
        ('anti-inflamasi',  '🛡️ Anti Inflamasi'),
        ('jantung-sehat',   '❤️ Jantung Sehat'),
        ('diet-friendly',   '⚖️ Diet Friendly'),
        ('tinggi-vitamin',  '🍊 Tinggi Vitamin'),
    ]

    food_name           = models.CharField(max_length=100, verbose_name="Nama Makanan Asal")
    food_icon           = models.CharField(max_length=10, default="🍽️", verbose_name="Icon Makanan Asal")
    healthy_alternative = models.CharField(max_length=100, verbose_name="Alternatif Sehat")
    alternative_icon    = models.CharField(max_length=10, default="✅", verbose_name="Icon Alternatif")
    benefit_tag         = models.CharField(max_length=50, choices=BENEFIT_CHOICES, verbose_name="Manfaat Utama")
    description         = models.TextField(blank=True, verbose_name="Penjelasan Manfaat")
    calorie_diff        = models.IntegerField(default=0, verbose_name="Selisih Kalori (kkal/100g)", help_text="Isi negatif jika alternatif lebih rendah kalori. Contoh: -80")
    related_tags        = models.CharField(max_length=200, blank=True, verbose_name="Tag Artikel Terkait", help_text="Pisahkan dengan koma. Contoh: Nutrisi,Diet,Gula")
    is_active           = models.BooleanField(default=True, verbose_name="Aktif")

    class Meta:
        ordering = ['food_name']
        verbose_name = "Pengganti Makanan"
        verbose_name_plural = "Pengganti Makanan"

    def __str__(self):
        return f"{self.food_name} → {self.healthy_alternative}"

    def get_benefit_label(self):
        return dict(self.BENEFIT_CHOICES).get(self.benefit_tag, self.benefit_tag)