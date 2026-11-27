# Fredagsbarens event-system

Event-systemet til Fredagsbaren, hvor man kan oprette events, tilmelde/afmelde sig, og se hvem der deltager.


## Indhold

- `app.py`: Streamlit-applikationen, der håndterer frontend.
- `api.py`: Flask API, der håndterer backend-logik.
- `swagger.json`: Swagger-dokumentation for API'et.
- `pyproject.toml`: Projektkonfiguration og afhængigheder.
- `docker-compose.yml`: Docker-konfiguration til at køre applikationen i containere.
- `Dockerfile`: Instruktioner til at bygge Docker-billedet for applikationen.
- `.dockerignore`: Filer og mapper, der skal ignoreres af Docker.
- `uv.lock`: Låsefil for afhængigheder.

## Kør med Docker

- Forudsætning: Docker og Docker Compose installeret, og Docker Desktop skal køre.
- Kommando: `docker compose up --build`
- Åbn applikationen i din browser på: `http://localhost:8501` for frontend og `http://localhost:5000` for API'et.


## Kør lokalt uden Docker

- Installer afhængigheder: `uv sync`
- Kør først API'en i terminal 1: `uv run api.py`
- Kør derefter frontend i terminal 2: `uv run streamlit run app.py`
- Sørg for at køre API'en først, da frontend afhænger af den.


## Porte

- Frontend: `http://localhost:8501`
- API: `http://localhost:5000`
- API kan testes i Postman via: `http://localhost:5000/events`


## API-dokumentation

Swagger-dokumentationen for API'et findes i filen `swagger.json`. Du kan bruge online Swagger Editor ved at kopiere indholdet af `swagger.json` ind i editoren.

## Kendte begrænsninger

- Navnet er identiteten: API'et bruger kun navnet som identitet, hvilket betyder, at der ikke er nogen unik identifikator for brugere. Dette kan føre til problemer, hvis flere brugere har samme navn, og kan løses med unikke bruger ID'er.
- Ingen autentificering: API'et har ingen autentificeringsmekanismer, hvilket betyder, at alle kan tilgå og ændre data.
- Ingen databaseløsning: Data gemmes i hukommelsen, hvilket betyder, at alle data går tabt, når applikationen genstartes.
