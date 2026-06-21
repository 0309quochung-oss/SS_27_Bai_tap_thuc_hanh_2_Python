from abc import ABC, abstractmethod

# =========================
# ABSTRACT CLASS
# =========================
class BaseProduct(ABC):
    warehouse_name = "Amazon Logistics"
    base_storage_fee = 5000

    def __init__(self, product_code, product_name):
        self.product_code = product_code
        self.product_name = product_name.strip().upper()
        self.__stock_quantity = 0

    @property
    def stock_quantity(self):
        return self.__stock_quantity

    def _set_stock(self, quantity):
        self.__stock_quantity = quantity

    @abstractmethod
    def import_stock(self, quantity):
        pass

    @abstractmethod
    def export_stock(self, quantity):
        pass

    # Overloading +
    def __add__(self, other):
        if not isinstance(other, BaseProduct):
            return NotImplemented
        return self.stock_quantity + other.stock_quantity

    # Overloading <
    def __lt__(self, other):
        if not isinstance(other, BaseProduct):
            return NotImplemented
        return self.stock_quantity < other.stock_quantity

    @staticmethod
    def validate_product_code(code):
        return len(code) == 10 and code[0].isalpha()

    @classmethod
    def update_warehouse_name(cls, new_name):
        cls.warehouse_name = new_name


# =========================
# COLD STORAGE PRODUCT
# =========================
class ColdStorageProduct(BaseProduct):
    def __init__(self, code, name, temperature):
        super().__init__(code, name)
        self.required_temperature = temperature

    def import_stock(self, quantity):
        self._set_stock(self.stock_quantity + quantity)

    def export_stock(self, quantity):
        total = quantity * 1.05
        if total <= self.stock_quantity:
            self._set_stock(self.stock_quantity - total)
            print(f"Xuất kho thành công. Hao hụt 5%")

    def apply_cooling_cost(self):
        return self.stock_quantity * 3000


# =========================
# HAZARDOUS PRODUCT
# =========================
class HazardousProduct(BaseProduct):
    def __init__(self, code, name, limit):
        super().__init__(code, name)
        self.max_safety_limit = limit

    def import_stock(self, quantity):
        if self.stock_quantity + quantity > self.max_safety_limit:
            print("Vượt giới hạn an toàn!")
            return

        self._set_stock(self.stock_quantity + quantity)

    def export_stock(self, quantity):
        if quantity <= self.stock_quantity:
            self._set_stock(self.stock_quantity - quantity)


# =========================
# HYBRID PRODUCT
# =========================
class HybridPremiumProduct(ColdStorageProduct, HazardousProduct):

    def __init__(self, code, name, temperature, limit):
        BaseProduct.__init__(self, code, name)
        self.required_temperature = temperature
        self.max_safety_limit = limit

    def import_stock(self, quantity):
        if self.stock_quantity + quantity > self.max_safety_limit:
            print("Vượt giới hạn an toàn!")
            return

        self._set_stock(self.stock_quantity + quantity)

    def export_stock(self, quantity):
        total = quantity * 1.05

        if total <= self.stock_quantity:
            self._set_stock(self.stock_quantity - total)


# =========================
# DUCK TYPING
# =========================
class FedExCarrier:
    def ship_package(self, product, quantity):
        print(f"FedEx vận chuyển {quantity} sản phẩm.")


class DHLCarrier:
    def ship_package(self, product, quantity):
        print(f"DHL vận chuyển {quantity} sản phẩm.")


def dispatch_to_carrier(carrier, product, quantity):
    try:
        carrier.ship_package(product, quantity)
    except AttributeError:
        print("Đơn vị vận chuyển không hợp lệ!")


# =========================
# TEST
# =========================
p1 = ColdStorageProduct("AMZ0012345", "salmon fillet", -20)
p1.import_stock(100)

p2 = HazardousProduct("AMZ9999999", "chemical", 200)
p2.import_stock(150)

print("Tổng tồn kho:", p1 + p2)
print("P1 < P2 ?", p1 < p2)

fedex = FedExCarrier()
dispatch_to_carrier(fedex, p1, 20)

print("MRO:")
print(HybridPremiumProduct.mro())