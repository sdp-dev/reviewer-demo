import unittest

from shop.cart import apply_coupon, line_total, subtotal, total_with_tax


class TestLineTotal(unittest.TestCase):
    def test_small_order_has_no_discount(self):
        self.assertEqual(line_total(2.00, 3), 6.00)

    def test_bulk_discount_starts_at_exactly_ten(self):
        self.assertEqual(line_total(1.00, 10), 9.00)

    def test_bulk_discount_above_ten(self):
        self.assertEqual(line_total(1.00, 20), 18.00)

    def test_negative_quantity_rejected(self):
        with self.assertRaises(ValueError):
            line_total(1.00, -1)


class TestCart(unittest.TestCase):
    def test_subtotal(self):
        items = [{"price": 2.00, "qty": 3}, {"price": 1.00, "qty": 10}]
        self.assertEqual(subtotal(items), 15.00)

    def test_total_with_tax(self):
        self.assertEqual(total_with_tax([{"price": 10.00, "qty": 1}]), 10.80)



class TestCoupons(unittest.TestCase):
    def test_coupon_takes_flat_amount_off(self):
        self.assertEqual(apply_coupon(30.00, "SAVE5"), 25.00)

    def test_coupon_never_goes_negative(self):
        self.assertEqual(apply_coupon(10.00, "SAVE20"), 0.00)

    def test_no_coupon(self):
        self.assertEqual(apply_coupon(10.00, None), 10.00)

    def test_unknown_coupon_rejected(self):
        with self.assertRaises(ValueError):
            apply_coupon(10.00, "FAKE")


if __name__ == "__main__":
    unittest.main()
