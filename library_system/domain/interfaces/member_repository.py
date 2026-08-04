from abc import ABC, abstractmethod


class MemberRepository(ABC):

    @abstractmethod
    def add(self, member):
        pass

    @abstractmethod
    def get_by_id(self, member_id):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def update(self, member):
        pass

    @abstractmethod
    def delete(self, member_id):
        pass