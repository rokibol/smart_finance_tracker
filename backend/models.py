from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


class Category(models.Model):
    """ইউজারের খরচের ক্যাটাগরি (যেমন: Food, Rent, Salary)"""
    CATEGORY_TYPES = (
        ('INCOME', 'Income'),
        ('EXPENSE', 'Expense'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='categories')
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=10, choices=CATEGORY_TYPES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # একই ইউজারের একই নামের একাধিক ক্যাটাগরি থাকবে না
        unique_together = ('user', 'name', 'type')
        verbose_name_plural = "Categories"

    def __str__(self):
        return f"{self.name} ({self.type})"


class Transaction(models.Model):
    """ইউজারের আয় বা ব্যয়ের মেইন ট্রানজেকশন টেবিল"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='transactions')
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='transactions')
    amount = models.DecimalField(max_digits=12, decimal_places=2)  # বড় অ্যামাউন্টের জন্য Decimal নিরাপদ
    description = models.TextField(blank=True, null=True)
    date = models.DateField(db_index=True)  # ডেট দিয়ে ফিল্টারিং বেশি হবে, তাই Indexing করা হয়েছে
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date', '-created_at']  # লেটেস্ট ট্রানজেকশন আগে দেখাবে
        indexes = [
            models.Index(fields=['user', 'date']),  # লার্জ স্কেলে ইউজার ওয়াইজ রিপোর্ট খোঁজার জন্য কম্পোজিট ইনডেক্স
        ]

    def clean(self):
        """বিজনেস লজিক ভ্যালিডেশন: অ্যামাউন্ট কখনো ০ বা নেগেটিভ হতে পারবে না"""
        if self.amount <= 0:
            raise ValidationError("Transaction amount must be greater than zero.")
        
        # ক্যাটাগরি ও ট্রানজেকশন ওনার একই ইউজার কিনা চেক করা
        if self.category.user != self.user:
            raise ValidationError("Category does not belong to this user.")

    def save(self, *args, **kwargs):
        self.full_clean()  # সেভ হওয়ার আগে অবশ্যই clean() মেথড কল করবে
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username} - {self.amount} ({self.category.name})"
