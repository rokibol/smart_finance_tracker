import pytest
from datetime import date
from backend.models import Transaction
from backend.services import FinanceService

@pytest.mark.django_db
def test_finance_service_monthly_summary_calculation(test_user, expense_category):
    """টেস্ট করা হচ্ছে যে সার্ভিস লেয়ার ডাটাবেজ থেকে সঠিক হিসাব করতে পারছে কিনা"""
    # ১. Arrange
    Transaction.objects.create(user=test_user, category=expense_category, amount=500.00, date=date.today())
    Transaction.objects.create(user=test_user, category=expense_category, amount=250.00, date=date.today())

    # ২. Act
    today = date.today()
    summary = FinanceService.get_monthly_summary(user_id=test_user.id, month=today.month, year=today.year)

    # ③. Assert
    assert summary['total_expense'] == 750.00
    assert summary['total_income'] == 0.00
    assert summary['net_savings'] == -750.00
