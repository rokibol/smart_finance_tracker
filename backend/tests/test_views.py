import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

@pytest.fixture
def api_client():
    """টেস্টের জন্য কাস্টম এপিআই ক্লায়েন্ট ফিক্সচার"""
    return APIClient()


@pytest.mark.django_db
def test_unauthenticated_user_cannot_access_transactions(api_client):
    """টেস্ট: টোকেন ছাড়া ট্রানজেকশন এপিআই ব্লক করছে কিনা (Security Check)"""
    url = reverse('transaction-list')
    response = api_client.get(url)
    
    # টোকেন না থাকায় 401 Unauthorized রিটার্ন করা উচিত
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.django_db
def test_authenticated_user_can_access_transactions(api_client, test_user):
    """টেস্ট: সঠিক টোকেন বা অথেন্টিকেশন দিলে এপিআই ডেটা দিচ্ছে কিনা"""
    url = reverse('transaction-list')
    
    # ক্লায়েন্টকে ফোর্স অথেন্টিকেট করা (টোকেন সিমুলেট করা)
    api_client.force_authenticate(user=test_user)
    response = api_client.get(url)
    
    # অথেন্টিকেটেড হওয়ায় 200 OK পাওয়া উচিত
    assert response.status_code == status.HTTP_200_OK
