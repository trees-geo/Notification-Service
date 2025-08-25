import pika
import json

class Producer:
    def __init__(self, queue_name, exchange_name, routing_key):
        self.queue_name = queue_name
        self.exchange_name = exchange_name
        self.routing_key = routing_key

        # Create connection to RabbitMq Broker using its AMQP port 5672
        self.connection = pika.BlockingConnection(
            pika.ConnectionParameters(host='localhost', port=5672))
        self.channel = self.connection.channel()
        self.channel.exchange_declare(exchange=self.exchange_name, exchange_type="direct")
        self.channel.queue_declare(queue=self.queue_name)
        self.channel.queue_bind(
            exchange=self.exchange_name,
            queue=self.queue_name,
            routing_key=self.routing_key
        )

    def publish_message(self, message):
        self.channel.basic_publish(
            exchange=self.exchange_name,
            routing_key=self.routing_key,
            body=json.dumps(message))
        
    def close_connection(self):
        self.connection.close()