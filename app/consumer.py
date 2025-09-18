import json
from channels.generic.websocket import AsyncWebsocketConsumer

class ChargingStationConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.station_id = self.scope['url_route']['kwargs']['station_id']
        self.group_name = f"charging_station_{self.station_id}"

        # Join room group
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        # Leave room group
        await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        event_type = data.get("event")

        if event_type == "charging_status":
            # Broadcast to group
            await self.channel_layer.group_send(
                self.group_name,
                {
                    "type": "update_status",
                    "status": data.get("status"),
                    "energy": data.get("energy"),
                    "cost": data.get("cost"),
                },
            )

    async def update_status(self, event):
        await self.send(text_data=json.dumps({
            "status": event["status"],
            "energy": event["energy"],
            "cost": event["cost"],
        }))
