from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from .producer import Producer

class Transactions(APIView):
    def post(self, request):
        sender_name = request.data.get("sender")
        receiver_name = request.data.get("receiver")
        amount = request.data.get("amount")

        publisher = Producer("transaction_sms", "money", "transaction.key")
        publisher.publish_message({
            "sender": sender_name,
            "receiver": receiver_name,
            "amount": amount
        })
        publisher.close_connection()
        return Response(
            data={"message": "Transaction done successfully!"}, 
            status=status.HTTP_201_CREATED
            )
    
