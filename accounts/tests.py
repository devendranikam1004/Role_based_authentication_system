from django.test import TestCase
from django.urls import reverse

from .models import User


class RoleBasedAuthTests(TestCase):
    def test_signup_creates_customer_and_redirects_to_dashboard(self):
        response = self.client.post(
            reverse('signup'),
            {
                'username': 'customer1',
                'email': 'customer@example.com',
                'first_name': 'Casey',
                'last_name': 'Customer',
                'role': User.Role.CUSTOMER,
                'phone_number': '9999999999',
                'address': '123 Main Street',
                'password1': 'StrongPass123!',
                'password2': 'StrongPass123!',
            },
        )

        self.assertRedirects(response, reverse('dashboard'))
        user = User.objects.get(username='customer1')
        self.assertEqual(user.role, User.Role.CUSTOMER)

    def test_internal_role_requires_employee_id(self):
        response = self.client.post(
            reverse('signup'),
            {
                'username': 'staff1',
                'email': 'staff@example.com',
                'first_name': 'Sam',
                'last_name': 'Staff',
                'role': User.Role.STAFF,
                'password1': 'StrongPass123!',
                'password2': 'StrongPass123!',
            },
        )

        self.assertContains(response, 'Employee ID is required', status_code=200)
        self.assertFalse(User.objects.filter(username='staff1').exists())

    def test_admin_only_user_management_rejects_customer(self):
        user = User.objects.create_user(
            username='customer2',
            email='customer2@example.com',
            password='StrongPass123!',
            role=User.Role.CUSTOMER,
        )
        self.client.force_login(user)

        response = self.client.get(reverse('user_management'))
        self.assertRedirects(response, reverse('dashboard'))

    def test_admin_can_view_user_management(self):
        admin = User.objects.create_user(
            username='admin1',
            email='admin@example.com',
            password='StrongPass123!',
            role=User.Role.ADMIN,
        )
        self.client.force_login(admin)

        response = self.client.get(reverse('user_management'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'User Management')
