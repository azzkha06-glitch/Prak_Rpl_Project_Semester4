from django.db import models

class Mahasiswa(models.Model):
    nim = models.CharField(max_length=20)
    nama = models.CharField(max_length=100)
    programstudi = models.CharField(max_length=100)
    angkatan = models.IntegerField(default=2025)

    def __str__(self):
        return f"{self.nim} - {self.nama}"