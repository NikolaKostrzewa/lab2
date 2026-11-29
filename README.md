# Moje hobby – Żużel (Stal Gorzów)

Rozbudowana aplikacja webowa w Django prezentująca hobby związane z żużlem (ze szczególnym uwzględnieniem Stali Gorzów), oparta na bazie danych SQLite i ORM.

## Model i pola (`SpeedwayItem`)
* `title` (`CharField`) – tytuł wpisu/wydarzenia
* `description` (`TextField`) – szczegółowy opis
* `points` (`IntegerField`) – liczba punktów
* `event_date` (`DateField`) – data wydarzenia
* `is_favorite` (`BooleanField`) – oznaczenie ulubionego wpisu

## Uruchomienie aplikacji
1. Wejdź do katalogu projektu (`moje_hobby`).
2. Uruchom serwer deweloperski:
   ```bash
   python manage.py runserver