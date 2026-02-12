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

if __name__ == '__main__':
    stripe = StripePaymentService()
    external = ExternalPaymentService()
    external2 = ExternalPaymentService_Malkier()
    Client.make_payment(external)