from django.contrib import admin
from .models import Car,Review,WatchlistItem,ECar,Wallet,Transaction,ChargingStation, ChargingSession, ChargeStation

admin.site.register(Car)
admin.site.register(Review)
admin.site.register(WatchlistItem)
admin.site.register(ECar)
admin.site.register(Wallet)
admin.site.register(Transaction)
admin.site.register(ChargingStation)
admin.site.register(ChargingSession)
admin.site.register( ChargeStation)
   