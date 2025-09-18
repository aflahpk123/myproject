import asyncio
import logging
from datetime import datetime
from ocpp.routing import on
from ocpp.v201 import ChargePoint as cp
from ocpp.v201 import call_result

logger = logging.getLogger(__name__)

class ChargePoint(cp):
    async def send_boot_notification(self):
        request = call_result.BootNotificationPayload(
            current_time=datetime.utcnow().isoformat(),
            interval=10,
            status="Accepted",
        )
        return request

    @on("BootNotification")
    async def on_boot_notification(self, charging_station, **kwargs):
        logger.info(f"Charging Station {charging_station} connected!")
        return await self.send_boot_notification()

    @on("StatusNotification")
    async def on_status_notification(self, status, **kwargs):
        logger.info(f"Status Update: {status}")
        return call_result.StatusNotificationPayload()
    
    @on("TransactionEvent")
    async def on_transaction_event(self, event_type, **kwargs):
        logger.info(f"Transaction Event: {event_type}")
        return call_result.TransactionEventPayload()
