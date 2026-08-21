import pytest
from django.contrib.auth.models import User
from backend.models import Category

@pytest.fixture
def test_user(db):
    """গ্লোবাল ইউজার ফিক্সচার"""
    return User.objects.create_user(username="john_doe", password="secure_password_123")

@pytest.fixture
def expense_category(test_user):
    """গ্লোবাল ক্যাটাগরি ফিক্সচার"""
    return Category.objects.create(user=test_user, name="Food", type="EXPENSE")
