from django.contrib import admin
from .models import Ptak, Zawody, Miejsce, PtakZawody, Rezerwacja

@admin.register(Ptak)
class PtakAdmin(admin.ModelAdmin):
    list_display = ('imie', 'gatunek', 'data_urodzenia', 'gotowosc_do_startu')
    list_filter = ('gotowosc_do_startu', 'gatunek')

@admin.register(Zawody)
class ZawodyAdmin(admin.ModelAdmin):
    list_display = ('miejsce', 'data', 'godzina', 'limit_miejsc', 'status_wydarzenia')
    list_filter = ('status_wydarzenia',)

@admin.register(Miejsce)
class MiejsceAdmin(admin.ModelAdmin):
    list_display = ('zawody', 'nr_miejsca', 'status')
    list_filter = ('status', 'zawody')

@admin.register(PtakZawody)
class PtakZawodyAdmin(admin.ModelAdmin):
    list_display = ('ptak', 'zawody', 'pozycja', 'czas', 'dystans')

@admin.register(Rezerwacja)
class RezerwacjaAdmin(admin.ModelAdmin):
    list_display = ('nazwisko', 'imie', 'zawody', 'miejsce', 'cena', 'status_zamowienia')
    list_filter = ('status_zamowienia', 'zawody')