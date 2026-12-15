
from dao.dashboard_dao import DashboardDAO


class DashboardService:

    @staticmethod
    def get_dashboard_stats():

        return DashboardDAO.get_dashboard_stats()
