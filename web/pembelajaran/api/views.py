from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from django.shortcuts import get_object_or_404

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
from pembelajaran.serializers import (
    UserSerializer,
    MataKuliahSerializer,
    KelasMahasiswaSerializer,
    MateriSerializer,
    KuisSerializer,
    SoalKuisSerializer,
    HasilKuisSerializer,
    NilaiAkhirSerializer,
)


def _list_get(queryset, serializer_class):
    serializer = serializer_class(queryset, many=True)
    return Response(serializer.data)


def _list_post(request, serializer_class):
    serializer = serializer_class(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


def _detail_put(request, obj, serializer_class):
    serializer = serializer_class(obj, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


def _detail_patch(request, obj, serializer_class):
    serializer = serializer_class(obj, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# User
class UserList(APIView):
    def get(self, request):
        return _list_get(User.objects.all(), UserSerializer)

    def post(self, request):
        return _list_post(request, UserSerializer)


class UserDetail(APIView):
    def get_object(self, pk):
        return get_object_or_404(User, pk=pk)

    def get(self, request, pk):
        return Response(UserSerializer(self.get_object(pk)).data)

    def put(self, request, pk):
        return _detail_put(request, self.get_object(pk), UserSerializer)

    def patch(self, request, pk):
        return _detail_patch(request, self.get_object(pk), UserSerializer)

    def delete(self, request, pk):
        self.get_object(pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# MataKuliah
class MataKuliahList(APIView):
    def get(self, request):
        return _list_get(MataKuliah.objects.all(), MataKuliahSerializer)

    def post(self, request):
        return _list_post(request, MataKuliahSerializer)


class MataKuliahDetail(APIView):
    def get_object(self, pk):
        return get_object_or_404(MataKuliah, pk=pk)

    def get(self, request, pk):
        return Response(MataKuliahSerializer(self.get_object(pk)).data)

    def put(self, request, pk):
        return _detail_put(request, self.get_object(pk), MataKuliahSerializer)

    def patch(self, request, pk):
        return _detail_patch(request, self.get_object(pk), MataKuliahSerializer)

    def delete(self, request, pk):
        self.get_object(pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# KelasMahasiswa
class KelasMahasiswaList(APIView):
    def get(self, request):
        return _list_get(KelasMahasiswa.objects.all(), KelasMahasiswaSerializer)

    def post(self, request):
        return _list_post(request, KelasMahasiswaSerializer)


class KelasMahasiswaDetail(APIView):
    def get_object(self, pk):
        return get_object_or_404(KelasMahasiswa, pk=pk)

    def get(self, request, pk):
        return Response(KelasMahasiswaSerializer(self.get_object(pk)).data)

    def put(self, request, pk):
        return _detail_put(request, self.get_object(pk), KelasMahasiswaSerializer)

    def patch(self, request, pk):
        return _detail_patch(request, self.get_object(pk), KelasMahasiswaSerializer)

    def delete(self, request, pk):
        self.get_object(pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# Materi
class MateriList(APIView):
    def get(self, request):
        return _list_get(Materi.objects.all(), MateriSerializer)

    def post(self, request):
        return _list_post(request, MateriSerializer)


class MateriDetail(APIView):
    def get_object(self, pk):
        return get_object_or_404(Materi, pk=pk)

    def get(self, request, pk):
        return Response(MateriSerializer(self.get_object(pk)).data)

    def put(self, request, pk):
        return _detail_put(request, self.get_object(pk), MateriSerializer)

    def patch(self, request, pk):
        return _detail_patch(request, self.get_object(pk), MateriSerializer)

    def delete(self, request, pk):
        self.get_object(pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# Kuis
class KuisList(APIView):
    def get(self, request):
        return _list_get(Kuis.objects.all(), KuisSerializer)

    def post(self, request):
        return _list_post(request, KuisSerializer)


class KuisDetail(APIView):
    def get_object(self, pk):
        return get_object_or_404(Kuis, pk=pk)

    def get(self, request, pk):
        return Response(KuisSerializer(self.get_object(pk)).data)

    def put(self, request, pk):
        return _detail_put(request, self.get_object(pk), KuisSerializer)

    def patch(self, request, pk):
        return _detail_patch(request, self.get_object(pk), KuisSerializer)

    def delete(self, request, pk):
        self.get_object(pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# SoalKuis
class SoalKuisList(APIView):
    def get(self, request):
        return _list_get(SoalKuis.objects.all(), SoalKuisSerializer)

    def post(self, request):
        return _list_post(request, SoalKuisSerializer)


class SoalKuisDetail(APIView):
    def get_object(self, pk):
        return get_object_or_404(SoalKuis, pk=pk)

    def get(self, request, pk):
        return Response(SoalKuisSerializer(self.get_object(pk)).data)

    def put(self, request, pk):
        return _detail_put(request, self.get_object(pk), SoalKuisSerializer)

    def patch(self, request, pk):
        return _detail_patch(request, self.get_object(pk), SoalKuisSerializer)

    def delete(self, request, pk):
        self.get_object(pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# HasilKuis
class HasilKuisList(APIView):
    def get(self, request):
        return _list_get(HasilKuis.objects.all(), HasilKuisSerializer)

    def post(self, request):
        return _list_post(request, HasilKuisSerializer)


class HasilKuisDetail(APIView):
    def get_object(self, pk):
        return get_object_or_404(HasilKuis, pk=pk)

    def get(self, request, pk):
        return Response(HasilKuisSerializer(self.get_object(pk)).data)

    def put(self, request, pk):
        return _detail_put(request, self.get_object(pk), HasilKuisSerializer)

    def patch(self, request, pk):
        return _detail_patch(request, self.get_object(pk), HasilKuisSerializer)

    def delete(self, request, pk):
        self.get_object(pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# NilaiAkhir
class NilaiAkhirList(APIView):
    def get(self, request):
        return _list_get(NilaiAkhir.objects.all(), NilaiAkhirSerializer)

    def post(self, request):
        return _list_post(request, NilaiAkhirSerializer)


class NilaiAkhirDetail(APIView):
    def get_object(self, pk):
        return get_object_or_404(NilaiAkhir, pk=pk)

    def get(self, request, pk):
        return Response(NilaiAkhirSerializer(self.get_object(pk)).data)

    def put(self, request, pk):
        return _detail_put(request, self.get_object(pk), NilaiAkhirSerializer)

    def patch(self, request, pk):
        return _detail_patch(request, self.get_object(pk), NilaiAkhirSerializer)

    def delete(self, request, pk):
        self.get_object(pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)