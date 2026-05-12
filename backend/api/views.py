from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Pengaduan
from .serializers import PengaduanSerializer


# GET semua data
@api_view(['GET'])
def get_pengaduan(request):
    data = Pengaduan.objects.all().order_by('-id')
    serializer = PengaduanSerializer(data, many=True)
    return Response(serializer.data)


# POST tambah data
@api_view(['POST'])
def add_pengaduan(request):
    serializer = PengaduanSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# PUT edit data
@api_view(['PUT'])
def update_pengaduan(request, pk):
    pengaduan = Pengaduan.objects.get(id=pk)

    serializer = PengaduanSerializer(
        pengaduan,
        data=request.data
    )

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors)


# DELETE hapus data
@api_view(['DELETE'])
def delete_pengaduan(request, pk):
    pengaduan = Pengaduan.objects.get(id=pk)
    pengaduan.delete()

    return Response({
        "message": "Data berhasil dihapus"
    })