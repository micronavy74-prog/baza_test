from django.contrib import admin
from .models import Ptak, Event, Wynik, Rezerwacja

@admin.register(Ptak)
class PtakAdmin(admin.ModelAdmin):
    list_display = ('imie', 'rasa', 'wiek', 'status') # Wyświetla kolumny [cite: 60]
    list_filter = ('status', 'rasa') # Dodaje panel filtrowania po prawej

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('nazwa', 'miejsce', 'data')

@admin.register(Rezerwacja)
class RezerwacjaAdmin(admin.ModelAdmin):
    list_display = ('nazwisko_klienta', 'event', 'status')
    list_filter = ('status',) # Filtr statusów rezerwacji [cite: 196]