from locust import HttpUser, task, between

class SocialTalksUser(HttpUser):
    # Simulates a user waiting 1 to 5 seconds between actions
    wait_time = between(1, 5)
    
    @task(3) # This task is 3x more likely to happen
    def view_world_news(self):
        self.client.get("/news/world/")

    @task(1)
    def view_homepage(self):
        self.client.get("/")