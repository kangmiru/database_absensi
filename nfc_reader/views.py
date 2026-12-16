from django.shortcuts import render
from rest_framework import viewsets, status, response
from rest_framework.response import Response
from .models import *
from .serializers import *

# Create your views here.
class UserView(viewsets.ModelViewSet):
    serializer_class= UserSerializer

    def get_queryset(self):
        return User.objects.all()

    def get_object(self, pk):
        try:
            return User.objects.get(pk=pk)
        except User.DoesNotExist:
            return status.HTTP_400_BAD_REQUEST

    def list(self):
        query = self.get_queryset()
        serializer = self.serializer_class(query, many=True)
        data = serializer.data

        response = {
            'message': 'data ditampilkan',
            'status': status.HTTP_200_OK,
            'data': data
        }

        return Response(response, status=status.HTTP_200_OK)

    def create(self, request):
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            user = serializer.save()

            response = {
                'message': 'data berhasil ditambahkan',
                'status': status.HTTP_200_OK,
                'data': serializer.data
            }
            return Response(response, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request, pk, format=None):
        user = self.get_object(pk)
        serializer = self.get_serializer(user)

        response = {
            'message' : 'data ditemukan',
            'status' : status.HTTP_200_OK,
            'data' : serializer.data,
        }

        return Response(response, status=status.HTTP_200_OK)

    def update(self, request, pk, format=None):
        user = self.get_object(pk)
        serializer = self.serializer_class(user, data=request.data)
        if serializer.is_valid():
            serializer.save()

            response = {
                'message': 'data berhasil diupdate',
                'status': status.HTTP_200_OK,
                'data': serializer.data,
            }

            return Response(response, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk, format=None):
        user = self.get_object(pk)
        user.delete()

        response = {
            'message': 'data berhasil dihapus',
            'status': status.HTTP_200_OK
        }

        return Response(response, status=status.HTTP_200_OK)

class RoleView(viewsets.ModelViewSet):
    serializer_class = RoleSerializer

    def get_queryset(self):
        return Role.objects.all()

    def get_object(self, pk):
        try:
            return Role.objects.get(pk=pk)
        except Role.DoesNotExist:
            return status.HTTP_400_BAD_REQUEST

    def list(self):
        query = self.get_queryset()
        serializer = self.serializer_class(query, many=True)
        data = serializer.data

        response = {
            'message': 'data ditampilkan',
            'status': status.HTTP_200_OK,
            'data' : data
        }

        return Response(response, status=status.HTTP_200_OK)

    def create(self, request):
        serializer = self.serializer_class(request)
        if serializer.is_valid():
            serializer.save()

            response = {
                'message': 'data berhasil ditambahkan',
                'status': status.HTTP_200_OK,
                'data': serializer.data,
            }
            return Response(response, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request, pk, format=None):
        role = self.get_object(pk)
        serializer = self.serializer_class(role)

        response = {
            'message' : 'data ditemukan',
            'status' : status.HTTP_200_OK,
            'data' : serializer.data,
        }

        return Response(response, status=status.HTTP_200_OK)

    def update(self, request, pk, format=None):
        role = self.get_object(pk)
        serializer = self.get_serializer(role, data=request.data)
        if serializer.is_valid():
            serializer.save()

            response = {
                'message': 'data berhasil diupdate',
                'status': status.HTTP_200_OK,
                'data': serializer.data,
            }

            return Response(response, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk, format=None):
        role = self.get_object(pk)
        role.delete()

        response = {
            'message': 'data berhasil dihapus',
            'status': status.HTTP_200_OK
        }

        return Response(response, status=status.HTTP_200_OK)

class UserRoleView(viewsets.ModelViewSet):
    serializer_class = UserRoleSerializer

    def get_queryset(self):
        return UserRole.objects.all()

    def get_object(self, pk):
        try:
            return UserRole.objects.get(pk=pk)
        except UserRole.DoesNotExist:
            return status.HTTP_400_BAD_REQUEST

    def list(self):
        query = self.get_queryset()
        serializer = self.serializer_class(query, many=True)
        data = serializer.data

        response = {
            'message': 'data ditampilkan',
            'status': status.HTTP_200_OK,
            'data' : data
        }

        return Response(response, status=status.HTTP_200_OK)

    def create(self, request):
        serializer = self.serializer_class(request)
        if serializer.is_valid():
            serializer.save()
            response = {
                'message': 'data berhasil ditambahkan',
                'status': status.HTTP_200_OK,
                'data': serializer.data,
            }
            return Response(response, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request, pk):
        userRole = self.get_object(pk)
        serializer = self.serializer_class(userRole)

        response = {
            'message' : 'data ditemukan',
            'status' : status.HTTP_200_OK,
            'data' : serializer.data,
        }

        return Response(response, status=status.HTTP_200_OK)

    def update(self, request, pk):
        userRole = self.get_object(pk)
        serializer = self.serializer_class(userRole, data = request.data)
        if serializer.is_valid():
            serializer.save()

            response = {
                'message': 'data berhasil diupdate',
                'status': status.HTTP_200_OK,
                'data': serializer.data,
            }

            return Response(response, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        userRole = self.get_object()
        userRole.delete(pk)

        response = {
            'message': 'data berhasil dihapus',
            'status': status.HTTP_200_OK
        }

        return Response(response, status=status.HTTP_200_OK)

class NfcCardView(viewsets.ModelViewSet):
    serializer_class = NfcSerializer

    def get_queryset(self):
        return NfcCard.objects.all()

    def get_object(self, pk):
        try:
            return NfcCard.objects.get(pk=pk)
        except NfcCard.DoesNotExist():
            return status.HTTP_400_BAD_REQUEST

    def list(self):
        query = self.get_queryset()
        serializer = self.serializer_class(query, many=True)
        data = serializer.data()

        response = {
            'message': 'data ditampilkan',
            'status': status.HTTP_200_OK,
            'data' : data
        }

        return Response(response, status=status.HTTP_200_OK)

    def create(self, request):
        serializer = self.serializer_class(request)
        if serializer.is_valid():
            serializer.save()

            response = {
                'message': 'data berhasil ditambahkan',
                'status': status.HTTP_200_OK,
                'data': serializer.data,
            }
            return Response(response, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request, pk):
        nfc = self.get_object(pk)
        serializer = self.serializer_class(nfc)

        response = {
            'message': 'data berhasil ditemukan',
            'status': status.HTTP_200_OK,
            'data': serializer.data
        }

        return Response(response, status=status.HTTP_200_OK)

    def update(self, request, pk):
        nfc = self.get_object(pk)
        serializer = self.serializer_class(nfc, data=request.data)

        if serializer.is_valid():
            serializer.save()

            response = {
                'message': 'data berhasil dirubah',
                'status': status.HTTP_200_OK,
                'data': serializer.data
            }

            return Response(response, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        nfc = self.get_object(pk)
        nfc.delete()

        response = {
            'message': 'data berhasil dihapus',
            'status': status.HTTP_200_OK
        }

        return Response(response, status=status.HTTP_200_OK)

class AttendanceViews(viewsets.ModelViewSet):
    serializer_class = AttendanceSerializer

    def get_queryset(self):
        return Attendance.objects.all()

    def get_object(self, pk):
        return Attendance.objects.get(pk=pk)

    def list(self):
        query = self.get_queryset()
        serializer = self.serializer_class(query, many=True)
        data = serializer.data()

        response = {
            'message': 'data ditampilkan',
            'status': status.HTTP_200_OK,
            'data': data,
        }

        return Response(response, status=status.HTTP_200_OK)

    def create(self, request, *args, **kwargs):
        serializer = self.serializer_class(request)
        if serializer.is_valid():
            serializer.save()

            response = {
                'message': 'data berhasil ditambahkan',
                'status': status.HTTP_200_OK,
                'data': serializer.data,
            }

            return Response(response, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request, pk):
        attendance = self.get_object(pk)
        serializer = self.serializer_class(attendance)

        response = {
            'message': 'data berhasil ditemukan',
            'status': status.HTTP_200_OK,
            'data': serializer.data
        }

        return Response(response, status=status.HTTP_200_OK)

    def update(self, request, pk):
        attendance = self.get_object(pk)
        serializer = self.serializer_class(attendance, data=request.data)

        if serializer.is_valid():
            serializer.save()

            response = {
                'message': 'data berhasil diupdate',
                'status': status.HTTP_200_OK,
                'data': serializer.data
            }

            return Response(response, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        attendance = self.get_object(pk)
        attendance.delete()

        response = {
            'message': 'data berhasil dihapus',
            'status': status.HTTP_200_OK,
        }