from rest_framework import serializers
from pembelajaran.models import ( 
    User,
    MataKuliah,
    KelasMahasiswa,
    Materi,
    Kuis,
    SoalKuis,
    HasilKuis,
    NilaiAkhir,
)

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "nomor_induk",
            "nama",
            "email",
            "password",
            "role",
        ]
        extra_kwargs = {
            "password": {"write_only": True},
        }


class MataKuliahSerializer(serializers.ModelSerializer):
    dosen_nama = serializers.CharField(source="dosen.nama_lengkap", read_only=True)

    class Meta:
        model = MataKuliah
        fields = [
            "id",
            "kode_mk",
            "nama_mk",
            "sks",
            "dosen",
            "dosen_nama",
        ]

class KelasMahasiswaSerializer(serializers.ModelSerializer):
    class Meta:
        model = KelasMahasiswa
        fields = ["id", "mahasiswa", "mata_kuliah", "semester"]

class MateriSerializer(serializers.ModelSerializer):
    class Meta:
        model = Materi
        fields = ["id", "mata_kuliah", "pertemuan_ke", "judul", "file_url"]

class KuisSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kuis
        fields = [
            "id",
            "mata_kuliah",
            "judul",
            "durasi_menit",
            "waktu_mulai",
            "waktu_selesai",
        ]

class SoalKuisSerializer(serializers.ModelSerializer):
    class Meta:
        model = SoalKuis
        fields = [
            "id",
            "kuis",
            "pertanyaan",
            "opsi_a",
            "opsi_b",
            "opsi_c",
            "opsi_d",
            "kunci_jawaban",
        ]

class HasilKuisSerializer(serializers.ModelSerializer):
    class Meta:
        model = HasilKuis
        fields = ["id", "kuis", "mahasiswa", "nilai", "submitted_at"]
        read_only_fields = ["submitted_at"]


class NilaiAkhirSerializer(serializers.ModelSerializer):
    class Meta:
        model = NilaiAkhir
        fields = [
            "id",
            "kelas_mahasiswa",
            "nilai_tugas",
            "nilai_uts",
            "nilai_uas",
            "nilai_akhir",
            "grade",
        ]