from django.contrib import admin

from .models import (
    User,
    MataKuliah,
    KelasMahasiswa,
    Materi,
    Kuis,
    SoalKuis,
    HasilKuis,
    NilaiAkhir,
)

admin.site.register(User)
admin.site.register(MataKuliah)
admin.site.register(KelasMahasiswa)
admin.site.register(Materi)
admin.site.register(Kuis)
admin.site.register(SoalKuis)
admin.site.register(HasilKuis)
admin.site.register(NilaiAkhir)