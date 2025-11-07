from rest_framework.views import APIView
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Customer
from .serializers import CustomerSerializer
from .utils import standard_response
from django.db.models import Count
import requests


class CustomerListCreateAPIView(APIView):

    def get(self, request):
        customers = Customer.objects.all().order_by('-created_at')
        serializer = CustomerSerializer(customers, many=True)
        return standard_response(
            msg="Customer list fetched successfully",
            data=serializer.data
        )

    def post(self, request):
        serializer = CustomerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return standard_response(
                msg="Customer created successfully",
                data=serializer.data,
                status_code=status.HTTP_201_CREATED
            )
        return standard_response(
            msg="Validation failed",
            data=serializer.errors,
            success=False,
            error=True,
            status_code=status.HTTP_400_BAD_REQUEST
        )


class CustomerDetailAPIView(APIView):

    def get_object(self, pk):
        return get_object_or_404(Customer, pk=pk)

    def get(self, request, pk):
        customer = self.get_object(pk)
        serializer = CustomerSerializer(customer)
        return standard_response(
            msg="Customer details fetched successfully",
            data=serializer.data
        )

    def put(self, request, pk):
        customer = self.get_object(pk)
        serializer = CustomerSerializer(customer, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return standard_response(
                msg="Customer updated successfully",
                data=serializer.data
            )
        return standard_response(
            msg="Validation failed",
            data=serializer.errors,
            success=False,
            error=True,
            status_code=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        customer = self.get_object(pk)
        customer.delete()
        return standard_response(
            msg="Customer deleted successfully",
            data=None
        )


class ExternalAPIFetchView(APIView):

    def get(self, request):
        resp = requests.get('https://jsonplaceholder.typicode.com/posts')
        if resp.status_code == 200:
            data = resp.json()[:5]
            return standard_response(
                msg="External data fetched successfully",
                data=data
            )
        return standard_response(
            msg="Failed to fetch external API",
            success=False,
            error=True,
            data=None,
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE
        )


class CustomerStatsAPIView(APIView):
    def get(self, request):
        qs = Customer.objects.extra({'day': "date(created_at)"}).values('day').annotate(count=Count('id')).order_by('day')
        return standard_response(
            msg="Customer stats fetched successfully",
            data=list(qs)
        )
