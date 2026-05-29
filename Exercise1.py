servers = [
    {"hostname": "web-prod-01", "cpu": 45, "status": "active"},
    {"hostname": "db-prod-01", "cpu": 88, "status": "active"},
    {"hostname": "cache-01", "cpu": 12, "status": "maintenance"},
    {"hostname": "web-prod-02", "cpu": 92, "status": "active"},
    {"hostname": "auth-service", "cpu": 50, "status": "stopped"},
]


def check_infrastructure(servers):
    for server in servers:
        hostname = server["hostname"]
        cpu = server["cpu"]
        if server["status"] == "stopped":
            print(f"ALERT {hostname} is DOWN")
        elif server["status"] == "active" and server["cpu"] > 80:
            print(f"WARNING {hostname} high CPU usage: {cpu}%")
        else:
            print(f"OK {hostname} is healthy")


check_infrastructure(servers)
