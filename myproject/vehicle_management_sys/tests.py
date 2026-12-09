from django.test import TestCase


class VehicleRoutingTests(TestCase):
    def test_vehicle_list_is_available_at_root_path(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'vehicle_management_sys/vehicle_list.html')

    def test_vehicle_list_is_available_at_vehicles_path(self):
        response = self.client.get('/vehicles/')

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'vehicle_management_sys/vehicle_list.html')

    def test_existing_vehicle_list_route_remains_available(self):
        response = self.client.get('/vehicle_management_sys/vehicles/')

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'vehicle_management_sys/vehicle_list.html')
