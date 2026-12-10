from django.urls import path
from pembelajaran.api import views

urlpatterns = [
    path("users/", views.UserList.as_view(), name="user-list"),
    path("users/<int:pk>/", views.UserDetail.as_view(), name="user-detail"),
    path("MataKuliah/", views.MataKuliahList.as_view(), name="matakuliah-list"),
    path("MataKuliah/<int:pk>/", views.MataKuliahDetail.as_view(), name="matakuliah-detail"),
    path("kelas-mahasiswa/", views.KelasMahasiswaList.as_view(), name="kelas-mahasiswa-list"),
    path("kelas-mahasiswa/<int:pk>/", views.KelasMahasiswaDetail.as_view(), name="kelas-mahasiswa-detail"),
    path("materi/", views.MateriList.as_view(), name="materi-list"),
    path("materi/<int:pk>/", views.MateriDetail.as_view(), name="materi-detail"),
    path("kuis/", views.KuisList.as_view(), name="kuis-list"),
    path("kuis/<int:pk>/", views.KuisDetail.as_view(), name="kuis-detail"),
    path("soal-kuis/", views.SoalKuisList.as_view(), name="soal-kuis-list"),
    path("soal-kuis/<int:pk>/", views.SoalKuisDetail.as_view(), name="soal-kuis-detail"),
    path("hasil-kuis/", views.HasilKuisList.as_view(), name="hasil-kuis-list"),
    path("hasil-kuis/<int:pk>/", views.HasilKuisDetail.as_view(), name="hasil-kuis-detail"),
    path("nilai-akhir/", views.NilaiAkhirList.as_view(), name="nilai-akhir-list"),
    path("nilai-akhir/<int:pk>/", views.NilaiAkhirDetail.as_view(), name="nilai-akhir-detail"),
]