from ..Dau.college_dao import collegeDAO
from ..service.base_service import BaseService


class collegeService(BaseService):

    def get_dao(self):
        return collegeDAO()