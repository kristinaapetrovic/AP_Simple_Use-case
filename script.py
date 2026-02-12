from abc import ABC, abstractmethod


class ITarget(ABC):
    @abstractmethod
    def process_payment(self, amount:float, currency:str):
        pass

class StripePaymentService(ITarget):
    def process_payment(self, amount:float, currency:str):
        print("Processing Stripe payment")
        print(f"Amount: {amount} {currency}")

class Client:
    @staticmethod
    def make_payment(service:ITarget):
        service.process_payment(amount=100, currency="USD")

class ExternalPaymentService:
    def make_payment(self, data: dict):
        print("Processing payment")
        print(f"Amount: {data['total']}")
        print(f"Currency: {data['currency_code']}")

class ExternalPaymentService_Malkier:
    def create_payment(self, amount: str, currency: str):
        print("Processing payment")
        print(f"Amount: {amount} {currency}")

class ExternalPaymentServiceAdapter(ITarget):
    def __init__(self, adaptee: ExternalPaymentService):
        self.adaptee = adaptee
    def process_payment(self, amount: float, currency: str):
        data = {
            "total": amount,
            "currency_code": currency
        }
        self.adaptee.make_payment(data)

class MalkierPaymentServiceAdapter(ITarget):
    def __init__(self, adaptee: ExternalPaymentService_Malkier):
        self.adaptee = adaptee
    def process_payment(self, amount: float, currency: str):
        self.adaptee.create_payment(str(amount), currency)

if __name__ == '__main__':
    stripe = StripePaymentService()
    external1 = ExternalPaymentService()
    external2 = ExternalPaymentService_Malkier()
    adapter1 = ExternalPaymentServiceAdapter(external1)
    adapter2 = MalkierPaymentServiceAdapter(external2)
    Client.make_payment(adapter2)