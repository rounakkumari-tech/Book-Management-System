
from service.dashboard_service import DashboardService

stats = DashboardService.get_dashboard_stats()

print("\n===== DASHBOARD STATISTICS =====")

for key, value in stats.items():
    print(f"{key}: {value}")
