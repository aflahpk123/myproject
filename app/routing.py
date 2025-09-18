from django.urls import path
from your_app_name.consumers import ChargingStationConsumer

websocket_urlpatterns = [
    path("ws/charging/<str:station_id>/", ChargingStationConsumer.as_asgi()),
]
