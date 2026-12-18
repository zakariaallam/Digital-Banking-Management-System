
from digital_banking_management_system.transactions.models import Transaction
from digital_banking_management_system.transactions.schemas import TransactionResponse


class TransactionMapper:

    @staticmethod
    def to_response(transaction: Transaction) -> TransactionResponse:
        return TransactionResponse.model_validate(transaction)
