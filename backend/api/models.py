from django.db import models

class Pengaduan(models.Model):
    STATUS_CHOICES = [
        ('Belum diterima', 'Belum diterima'),
        ('Diproses', 'Diproses'),
        ('Selesai', 'Selesai'),
        ('Ditolak', 'Ditolak'),
    ]

    judul = models.CharField(max_length=200)
    deskripsi = models.TextField()

    pelapor = models.CharField(max_length=100)
    alamat = models.TextField()

    kategori = models.CharField(max_length=100)

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='Belum diterima'
    )

    file = models.ImageField(upload_to='laporan/', null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.judul