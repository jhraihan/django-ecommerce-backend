from unittest.mock import patch

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from backend.models import (
    Customer,
    Order,
    OrderCart,
    Product,
    ProductMainCategory,
    ProductSubCategory,
)


class CheckoutAndOrderTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="checkout-user", email="checkout@example.com", password="pass1234"
        )
        self.customer = Customer.objects.create(user=self.user, phone="01700000000")

        self.main_category = ProductMainCategory.objects.create(
            main_cat_name="Test Main Category",
            created_by=self.user,
        )
        self.sub_category = ProductSubCategory.objects.create(
            sub_cat_name="Test Sub Category",
            main_category=self.main_category,
            created_by=self.user,
        )
        self.product = Product.objects.create(
            product_name="Test Product",
            main_category=self.main_category,
            sub_category=self.sub_category,
            price=150.00,
            stock=10,
            created_by=self.user,
        )

    def test_order_save_generates_order_number(self):
        order = Order.objects.create(customer=self.customer)

        self.assertIsNotNone(order.order_number)
        self.assertTrue(order.order_number)

    @patch("backend.views.create_payment_request")
    def test_checkout_get_returns_cart_page(self, mock_create_payment_request):
        OrderCart.objects.create(
            customer=self.customer,
            product=self.product,
            quantity=2,
            is_order=False,
            is_active=True,
        )

        self.client.force_login(self.user)

        response = self.client.get(reverse("checkout"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "website/cart/cart.html")
        mock_create_payment_request.assert_not_called()
