from django.test import Client, TestCase
from django.urls import reverse

from .models import Product


class ProductCollaborationTests(TestCase):
    def test_product_created_by_one_request_is_visible_on_product_list(self):
        create_response = self.client.post(
            reverse("product_create"),
            {
                "product_name": "Shared item",
                "category": "Electronics",
                "price": "12.50",
                "quantity": "3",
            },
        )

        self.assertRedirects(create_response, reverse("product_list"))

        other_collaborator = Client()
        list_response = other_collaborator.get(reverse("product_list"))

        self.assertContains(list_response, "Shared item")
        self.assertContains(list_response, "Electronics")
        self.assertEqual(Product.objects.count(), 1)
