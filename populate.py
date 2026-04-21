from django.utils import timezone
from datetime import timedelta
from PtakiSpeed.models import Ptak, Event, Wynik, Rezerwacja # Zmień 'twoja_aplikacja' na nazwę swojej appki

# 1. Tworzenie Ptaków
ptak1 = Ptak.objects.create(imie="Błyskawica", rasa="Sokół wędrowny", wiek=3, status="GOTOWY")
ptak2 = Ptak.objects.create(imie="Huragan", rasa="Gołąb pocztowy", wiek=2, status="W_TRENINGU")
ptak3 = Ptak.objects.create(imie="Strzała", rasa="Jastrząb", wiek=4, status="GOTOWY")
ptak4 = Ptak.objects.create(imie="Wicher", rasa="Sokół", wiek=5, status="CHORY")

# 2. Tworzenie Wydarzeń (Eventów)
event1 = Event.objects.create(
    nazwa="Wielkie Derby Warszawy",
    miejsce="Stadion Narodowy",
    data=timezone.now() + timedelta(days=14),
    limit_miejsc=50
)

event2 = Event.objects.create(
    nazwa="Puchar Złotego Pióra",
    miejsce="Kraków, Błonia",
    data=timezone.now() - timedelta(days=5), # Wydarzenie zakończone
    limit_miejsc=100
)

# 3. Przypisanie ptaków do wydarzeń i uzupełnienie wyników
# Uwaga: Według logiki dodajemy tylko ptaki "GOTOWY"
Wynik.objects.create(
    ptak=ptak1,
    event=event2,
    pozycja=1,
    czas_przelotu=120.5,
    dystans=5.0,
    predkosc=149.3
)
Wynik.objects.create(
    ptak=ptak3,
    event=event2,
    pozycja=2,
    czas_przelotu=125.0,
    dystans=5.0,
    predkosc=144.0
)

# Przypisanie do przyszłego wydarzenia (bez wyników jeszcze)
Wynik.objects.create(ptak=ptak1, event=event1)

# 4. Tworzenie Rezerwacji Klientów
Rezerwacja.objects.create(
    event=event1,
    imie_klienta="Jan",
    nazwisko_klienta="Kowalski",
    email_klienta="jan.kowalski@example.com",
    numer_miejsca=1,
    status="OPLACONE"
)

Rezerwacja.objects.create(
    event=event1,
    imie_klienta="Anna",
    nazwisko_klienta="Nowak",
    email_klienta="anna.nowak@example.com",
    numer_miejsca=2,
    status="ZLOZONE"
)

print("Baza danych zasilina przykładowymi danymi sukcesywnie!")