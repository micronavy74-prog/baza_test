from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator

class Ptak(models.Model):
    STATUS_CHOICES = [
        ('gotowy', 'Gotowy'),
        ('w_treningu', 'W treningu'),
        ('odpoczywa', 'Odpoczywa'),
        ('chory', 'Chory'),
    ]
    imie = models.CharField(max_length=100)
    gatunek = models.CharField(max_length=100)
    data_urodzenia = models.DateField()
    gotowosc_do_startu = models.CharField(max_length=30, choices=STATUS_CHOICES)

    def __str__(self):
        return f"{self.imie} ({self.gatunek})"

    class Meta:
        verbose_name_plural = "Ptaki"

class Zawody(models.Model):
    STATUS_CHOICES = [
        ('zaplanowane', 'Zaplanowane'),
        ('anulowane', 'Anulowane'),
        ('w_trakcie', 'W trakcie'),
        ('odbyte', 'Odbyte'),
    ]
    admin = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, db_column='admin_id', related_name='zaplanowane_zawody')
    data = models.DateField()
    godzina = models.TimeField()
    miejsce = models.CharField(max_length=150)
    limit_miejsc = models.IntegerField(validators=[MinValueValidator(1)])
    opis = models.TextField(blank=True, null=True)
    status_wydarzenia = models.CharField(max_length=30, choices=STATUS_CHOICES)

    def __str__(self):
        return f"Zawody: {self.miejsce} ({self.data})"

    class Meta:
        verbose_name_plural = "Zawody"

class Miejsce(models.Model):
    STATUS_CHOICES = [
        ('wolne', 'Wolne'),
        ('zarezerwowane', 'Zarezerwowane'),
    ]
    zawody = models.ForeignKey(Zawody, on_delete=models.CASCADE, db_column='event_id', related_name='lista_miejsc')
    nr_miejsca = models.IntegerField(validators=[MinValueValidator(1)])
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='wolne')

    class Meta:
        unique_together = ('zawody', 'nr_miejsca')
        verbose_name_plural = "Miejsca"

    def __str__(self):
        return f"Miejsce nr {self.nr_miejsca} na: {self.zawody.miejsce}"

class PtakZawody(models.Model):
    ptak = models.ForeignKey(Ptak, on_delete=models.CASCADE, db_column='ptak_id', related_name='historia_zawodow')
    zawody = models.ForeignKey(Zawody, on_delete=models.CASCADE, db_column='event_id', related_name='lista_uczestnikow')
    admin = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, db_column='admin_id', related_name='wprowadzone_wyniki')
    pozycja = models.IntegerField(validators=[MinValueValidator(1)])
    czas = models.DurationField()
    dystans = models.DecimalField(max_digits=8, decimal_places=2)

    class Meta:
        unique_together = ('ptak', 'zawody')
        verbose_name = "Wynik ptaka"
        verbose_name_plural = "Tabela Ptak-Zawody"

class Rezerwacja(models.Model):
    STATUS_CHOICES = [
        ('złożone', 'Złożone'),
        ('opłacone', 'Opłacone'),
        ('anulowane', 'Anulowane'),
    ]
    imie = models.CharField(max_length=100)
    nazwisko = models.CharField(max_length=100)
    email = models.CharField(max_length=255)
    zawody = models.ForeignKey(Zawody, on_delete=models.CASCADE, db_column='event_id', related_name='rezerwacje')
    data_rezerwacji = models.DateTimeField(auto_now_add=True)
    status_zamowienia = models.CharField(max_length=30, choices=STATUS_CHOICES)
    miejsce = models.ForeignKey(Miejsce, on_delete=models.PROTECT, db_column='miejsce_id', related_name='rezerwacja_na_miejsce')
    cena = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        unique_together = ('zawody', 'miejsce')
        verbose_name_plural = "Rezerwacje"