from django.db import models


class User(models.Model):
    class Role(models.TextChoices):
        ADMIN = "admin", "Admin"
        DOSEN = "dosen", "Dosen"
        MAHASISWA = "mahasiswa", "Mahasiswa"

    nomor_induk = models.CharField(max_length=50, unique=True)
    nama = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.MAHASISWA,
    )

    def __str__(self):
        return f"{self.nomor_induk} - {self.nama}"


class MataKuliah(models.Model):
    kode_mk = models.CharField(max_length=20, unique=True)
    nama_mk = models.CharField(max_length=150)
    sks = models.PositiveIntegerField()
    dosen = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"role": User.Role.DOSEN},
        related_name="mata_kuliah_diampu",
    )

    def __str__(self):
        return f"{self.kode_mk} - {self.nama_mk}"


class KelasMahasiswa(models.Model):
    mahasiswa = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        limit_choices_to={"role": User.Role.MAHASISWA},
        related_name="kelas_diikuti",
    )
    mata_kuliah = models.ForeignKey(
        MataKuliah,
        on_delete=models.CASCADE,
        related_name="kelas_mahasiswa",
    )
    semester = models.CharField(max_length=20)

    class Meta:
        unique_together = ("mahasiswa", "mata_kuliah", "semester")

    def __str__(self):
        return f"{self.mahasiswa.nama} - {self.mata_kuliah.kode_mk} ({self.semester})"


class Materi(models.Model):
    mata_kuliah = models.ForeignKey(
        MataKuliah,
        on_delete=models.CASCADE,
        related_name="materi",
    )
    pertemuan_ke = models.PositiveIntegerField()
    judul = models.CharField(max_length=200)
    file_url = models.CharField(max_length=255)

    class Meta:
        unique_together = ("mata_kuliah", "pertemuan_ke")
        ordering = ["pertemuan_ke"]

    def __str__(self):
        return f"P{self.pertemuan_ke} - {self.judul} ({self.mata_kuliah.kode_mk})"


class Kuis(models.Model):
    mata_kuliah = models.ForeignKey(
        MataKuliah,
        on_delete=models.CASCADE,
        related_name="kuis",
    )
    judul = models.CharField(max_length=200)
    durasi_menit = models.PositiveIntegerField()
    waktu_mulai = models.DateTimeField()
    waktu_selesai = models.DateTimeField()

    def __str__(self):
        return f"{self.judul} ({self.mata_kuliah.kode_mk})"


class SoalKuis(models.Model):
    class KunciJawaban(models.TextChoices):
        A = "A", "A"
        B = "B", "B"
        C = "C", "C"
        D = "D", "D"

    kuis = models.ForeignKey(
        Kuis,
        on_delete=models.CASCADE,
        related_name="soal",
    )
    pertanyaan = models.TextField()
    opsi_a = models.CharField(max_length=255)
    opsi_b = models.CharField(max_length=255)
    opsi_c = models.CharField(max_length=255)
    opsi_d = models.CharField(max_length=255)
    kunci_jawaban = models.CharField(
        max_length=1,
        choices=KunciJawaban.choices,
    )

    def __str__(self):
        return f"Soal #{self.id} - {self.kuis.judul}"


class HasilKuis(models.Model):
    kuis = models.ForeignKey(
        Kuis,
        on_delete=models.CASCADE,
        related_name="hasil",
    )
    mahasiswa = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        limit_choices_to={"role": User.Role.MAHASISWA},
        related_name="hasil_kuis",
    )
    nilai = models.DecimalField(max_digits=5, decimal_places=2)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("kuis", "mahasiswa")

    def __str__(self):
        return f"{self.mahasiswa.nama} - {self.kuis.judul}: {self.nilai}"


class NilaiAkhir(models.Model):
    kelas_mahasiswa = models.OneToOneField(
        KelasMahasiswa,
        on_delete=models.CASCADE,
        related_name="nilai_akhir",
    )
    nilai_tugas = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    nilai_uts = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    nilai_uas = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    nilai_akhir = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    grade = models.CharField(max_length=5, blank=True)

    def __str__(self):
        return f"{self.kelas_mahasiswa} - {self.grade or '-'}"