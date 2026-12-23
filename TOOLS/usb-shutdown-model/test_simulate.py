import unittest

from simulate import Model, State


class UsbShutdownModelTests(unittest.TestCase):
    def test_transport_available_while_running(self):
        self.assertTrue(Model().transport_available)

    def test_handler_stops_before_transport_in_this_model(self):
        model = Model(state=State.SERVICES_STOPPING)
        self.assertTrue(model.transport_available)
        self.assertFalse(model.command_handler_available)
        self.assertEqual(
            model.receive_data(b"x"),
            "received: no application handler",
        )

    def test_powered_off_rejects_data(self):
        model = Model(state=State.POWERED_OFF)
        self.assertFalse(model.transport_available)
        self.assertEqual(
            model.receive_data(b"x"),
            "rejected: transport unavailable",
        )

    def test_data_receipt_does_not_authorize_unsigned_image(self):
        model = Model()
        self.assertEqual(
            model.receive_data(b"image"),
            "received: data only; no execution",
        )
        self.assertFalse(model.authorize_boot_image(False))
        self.assertTrue(model.authorize_boot_image(True))


if __name__ == "__main__":
    unittest.main()
