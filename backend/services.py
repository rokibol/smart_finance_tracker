from django.db.models import Sum
from backend.models import Transaction, Category
from django.core.exceptions import ValidationError

class FinanceService:
    """পুরো অ্যাপ্লিকেশনের ফিন্যান্সিয়াল লজিক হ্যান্ডেল করার সেন্ট্রাল সার্ভিস"""

    @staticmethod
    def get_monthly_summary(user_id, month, year):
        """নির্দিষ্ট মাসের টোটাল আয়, ব্যয় এবং নেট ব্যালেন্স হিসাব করা"""
        transactions = Transaction.objects.filter(
            user_id=user_id,
            date__year=year,
            date__month=month
        )

        # ডাটাবেজ লেভেলে ফিল্টার করে সামেশন (Sum) করা - লার্জ স্কেলের জন্য অত্যন্ত ফাস্ট
        total_income = transactions.filter(category__type='INCOME').aggregate(total=Sum('amount'))['total'] or 0
        total_expense = transactions.filter(category__type='EXPENSE').aggregate(total=Sum('amount'))['total'] or 0
        
        return {
            "total_income": float(total_income),
            "total_expense": float(total_expense),
            "net_savings": float(total_income - total_expense)
        }