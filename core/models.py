from django.db import models


class Visit(models.Model):
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    visited_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Visit from {self.ip_address} at {self.visited_at}"
