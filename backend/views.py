from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from backend.models import Transaction, Category
from backend.serializers import TransactionSerializer, CategorySerializer
from backend.services import FinanceService
from datetime import date

class CategoryViewSet(viewsets.ModelViewSet):
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]  # শুধুমাত্র লগইন করা ইউজার এক্সেস পাবে

    def get_queryset(self):
        # লার্জ স্কেল সিকিউরিটি: ইউজার যেন শুধু তার নিজের ক্যাটাগরি দেখতে পারে
        return Category.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class TransactionViewSet(viewsets.ModelViewSet):
    serializer_class = TransactionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Transaction.objects.filter(user=self.request.user).select_related('category') # select_related কুয়েরি অপ্টিমাইজ করে

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'], url_path='monthly-summary')
    def monthly_summary(self, request):
        """সার্ভিস লেয়ার ব্যবহার করে মান্থলি রিপোর্ট জেনারেট করার কাস্টম এপিআই অ্যান্ডপয়েন্ট"""
        today = date.today()
        month = request.query_params.get('month', today.month)
        year = request.query_params.get('year', today.year)

        try:
            summary = FinanceService.get_monthly_summary(
                user_id=request.user.id,
                month=int(month),
                year=int(year)
            )
            return Response(summary, status=status.HTTP_200_OK)
        except ValueError:
            return Response({"error": "Invalid month or year format"}, status=status.HTTP_400_BAD_REQUEST)
