import pika
import json
import threading

class Consumer(threading.Thread):
    def __init__(self, queue_name, exchange_name, routing_key):
        super().__init__()
        self.queue_name = queue_name
        self.exchange_name = exchange_name
        self.routing_key = routing_key

        self.connection = pika.BlockingConnection(
            pika.ConnectionParameters(host="localhost", port=5672)
        )
        self.channel = self.connection.channel()

        # Declare exchange & queue (must match producer)
        self.channel.exchange_declare(exchange=self.exchange_name, exchange_type="direct")
        self.channel.queue_declare(queue=self.queue_name)
        self.channel.queue_bind(
            exchange=self.exchange_name,
            queue=self.queue_name,
            routing_key=self.routing_key
        )
        self.consume_message()

    def consume_message(self):
        self.channel.basic_qos(prefetch_count=1)
        self.channel.basic_consume(
            queue=self.queue_name,
            on_message_callback=self.process_message,
            auto_ack=True
        )
         
    def process_message(self, ch, method, properties, body):
        message = json.loads(body)
        print(f"Received message: {message}")

    def run(self):
        print("Listening to new messages!!!")
        self.channel.start_consuming()