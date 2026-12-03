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

    def test_search_and_category_filters(self):
        Product.objects.create(
            product_name="USB adapter",
            category="Electronics",
            price=8.5,
            quantity=4,
        )
        Product.objects.create(
            product_name="Winter jacket",
            category="Clothing",
            price=45,
            quantity=2,
        )

        response = self.client.get(
            reverse("product_list"),
            {"search": "adapter", "category": "Electronics"},
        )

        self.assertContains(response, "USB adapter")
        self.assertNotContains(response, "Winter jacket")

    def test_product_can_be_updated_and_deleted(self):
        item = Product.objects.create(
            product_name="Old name",
            category="Electronics",
            price=10,
            quantity=1,
        )

        update_response = self.client.post(
            reverse("update_product", args=[item.id]),
            {
                "product_name": "New name",
                "category": "Furniture",
                "price": "25",
                "quantity": "5",
            },
        )
        self.assertRedirects(update_response, reverse("product_list"))
        item.refresh_from_db()
        self.assertEqual(item.product_name, "New name")
        self.assertEqual(item.category, "Furniture")

        delete_url = reverse("delete_product", args=[item.id])
        self.assertEqual(self.client.get(delete_url).status_code, 200)
        delete_response = self.client.post(delete_url)
        self.assertRedirects(delete_response, reverse("product_list"))
        self.assertFalse(Product.objects.exists())
