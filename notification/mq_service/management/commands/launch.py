from django.core.management.base import BaseCommand
from ...listener import Consumer
class Command(BaseCommand):
    help = 'Launches Listener for transaction messages'
    def handle(self, *args, **options):
        td = Consumer("transaction_sms", "money", "transaction.key")
        td.start()
        self.stdout.write("Started Consumer Thread")