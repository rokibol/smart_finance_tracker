import pytest
from django.core.exceptions import ValidationError
from datetime import date
from backend.models import Transaction, Category

@pytest.mark.django_db
def test_successful_transaction_creation(test_user, expense_category):
    """সঠিক ডেটা দিলে ট্রানজেকশন তৈরি হচ্ছে কিনা যাচাই"""
    # Arrange & Act
    transaction = Transaction.objects.create(
        user=test_user,
        category=expense_category,
        amount=150.50,
        date=date.today(),
        description="Lunch at restaurant"
    )
    
    # Assert
    assert transaction.id is not None
    assert transaction.amount == 150.50


@pytest.mark.django_db
def test_transaction_negative_amount_validation_fails(test_user, expense_category):
    """নেগেটিভ অ্যামাউন্ট দিলে ডাটাবেজ যেন রিজেক্ট করে (Security Check)"""
    # Arrange, Act & Assert
    with pytest.raises(ValidationError):
        Transaction.objects.create(
            user=test_user,
            category=expense_category,
            amount=-50.00,  # নেগেটিভ ভ্যালু
            date=date.today()
        )


@pytest.mark.django_db
def test_transaction_with_invalid_user_category_fails(test_user, db):
    """অন্য ইউজারের ক্যাটাগরি দিয়ে ট্রানজেকশন তৈরি করা ব্লক করা (Data Leakage Protection)"""
    # Arrange
    from django.contrib.auth.models import User
    hacker_user = User.objects.create_user(username="hacker", password="password")
    hacker_category = Category.objects.create(user=hacker_user, name="Hacking Asset", type="INCOME")

    # Act & Assert
    with pytest.raises(ValidationError):
        Transaction.objects.create(
            user=test_user,  # মূল ইউজার
            category=hacker_category,  # হ্যাকারের ক্যাটাগরি (ম্যাচ করবে না)
            amount=100.00,
            date=date.today()
        )
