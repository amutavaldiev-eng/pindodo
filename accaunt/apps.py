from django.apps import AppConfig


class AccauntConfig(AppConfig):
    name = 'accaunt'
    def ready(self):
        import accaunt.signals