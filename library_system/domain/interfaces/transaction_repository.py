from abc import ABC, abstractmethod


class TransactionRepository(ABC):

    @abstractmethod
    def add(self, transaction):
        pass

    @abstractmethod
    def get_by_id(self, transaction_id):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def get_by_member(self, member_id):
        pass

    @abstractmethod
    def update(self, transaction):
        pass