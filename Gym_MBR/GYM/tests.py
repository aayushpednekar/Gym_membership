from django.test import TestCase
from django.db.models.deletion import ProtectedError

from .models import Gym, MembershipType


class MembershipWorkflowTests(TestCase):
    def setUp(self):
        self.plan = MembershipType.objects.create(
            name='Monthly',
            price='49.99',
            duration=1,
        )

    def test_dashboard_and_member_list_load(self):
        Gym.objects.create(
            name='Taylor Member',
            age=28,
            city='Springfield',
            membership_type=self.plan,
        )

        dashboard = self.client.get('/')
        member_list = self.client.get('/members/')

        self.assertEqual(dashboard.status_code, 200)
        self.assertContains(dashboard, '1')
        self.assertEqual(member_list.status_code, 200)
        self.assertContains(member_list, 'Taylor Member')

    def test_member_can_be_created_edited_and_deleted(self):
        response = self.client.post(
            '/members/add/',
            {
                'name': 'Jordan Member',
                'age': 31,
                'city': 'Springfield',
                'email': 'jordan@example.com',
                'phone': '555-0101',
                'membership_type': self.plan.pk,
                'joined_on': '2026-12-18',
            },
        )
        member = Gym.objects.get(name='Jordan Member')
        self.assertRedirects(response, '/members/')

        response = self.client.post(
            f'/members/{member.pk}/edit/',
            {
                'name': 'Jordan Updated',
                'age': 32,
                'city': 'Springfield',
                'email': 'jordan@example.com',
                'phone': '555-0101',
                'membership_type': self.plan.pk,
                'joined_on': '2026-12-18',
            },
        )
        member.refresh_from_db()
        self.assertEqual(member.name, 'Jordan Updated')
        self.assertRedirects(response, '/members/')

        response = self.client.post(f'/members/{member.pk}/delete/')
        self.assertRedirects(response, '/members/')
        self.assertFalse(Gym.objects.filter(pk=member.pk).exists())

    def test_member_search_and_invalid_age(self):
        Gym.objects.create(
            name='Casey Member',
            age=25,
            city='Springfield',
            membership_type=self.plan,
        )

        response = self.client.get('/members/', {'q': 'Springfield'})
        self.assertContains(response, 'Casey Member')

        response = self.client.post(
            '/members/add/',
            {
                'name': 'Invalid Member',
                'age': 0,
                'city': 'Springfield',
                'membership_type': self.plan.pk,
                'joined_on': '2026-12-18',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Gym.objects.filter(name='Invalid Member').exists())

    def test_plans_page_and_empty_plan_registration_state(self):
        response = self.client.get('/plans/')
        self.assertContains(response, 'Monthly')
        self.assertContains(response, '1 month')

        self.plan.delete()
        response = self.client.get('/members/add/')
        self.assertContains(response, 'create a membership plan')
        self.assertContains(response, '/admin/GYM/membershiptype/add/')

    def test_membership_plan_cannot_be_deleted_while_in_use(self):
        Gym.objects.create(
            name='Protected Member',
            age=25,
            city='Springfield',
            membership_type=self.plan,
        )

        with self.assertRaises(ProtectedError):
            self.plan.delete()
