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

if __name__ == '__main__':
    stripe = StripePaymentService()
    external = ExternalPaymentService()
    Client.make_payment(external)