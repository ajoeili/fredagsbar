import os
import streamlit as st
import httpx

# Adressen læses fra miljøvariablen API_URL
# Er den ikke sat lokalt, bruges localhost
API_URL = os.environ.get("API_URL", "http://localhost:5000")

st.title("Fredagsbarens events")

# ----- SIDEBAR: Navn og opret event-formular -----
with st.sidebar:
    # Brugeren kan indtaste sit navn, som gemmes i session_state
    st.text_input("Dit navn", key="my_name")

    st.subheader("Opret event")
    with st.form("create_event_form"):
        title = st.text_input("Titel")
        date = st.date_input("Dato")
        capacity = st.number_input("Kapacitet", min_value=1, step=1)
        submitted = st.form_submit_button("Opret event")

    if submitted:
        try:
            response = httpx.post(
                f"{API_URL}/events",
                json={"title": str(title), "date": str(date), "capacity": int(capacity)},
                timeout=2,
            )
            response.raise_for_status()
            st.success("Event oprettet!")
        except httpx.HTTPStatusError as e:
            st.error(f"Fejl: {e.response.json().get('error')}")
        except httpx.ConnectError:
            st.error("Kunne ikke oprette forbindelse til API'et. Er serveren kørende?")
        except httpx.TimeoutException:
            st.error("Forespørgslen tog for lang tid. Prøv igen senere.")

# Hent det gemte navn fra session_state, hvis det findes
name = st.session_state.get("my_name", "")
st.write(f"Hej {name}!")

# ----- HENT EVENTS FRA API -----
try:
    response = httpx.get(f"{API_URL}/events", timeout=2)
    response.raise_for_status()
    events = response.json()
except httpx.ConnectError:
    st.error("Kunne ikke oprette forbindelse til API'et. Er serveren kørende?")
    st.stop()
except httpx.TimeoutException:
    st.error("Forespørgslen tog for lang tid. Prøv igen senere.")
    st.stop()
except httpx.HTTPStatusError:
    st.error("Der opstod en fejl ved hentning af events. Prøv igen senere.")
    st.stop()

# ----- VIS EVENTS I EN TABEL -----
rows = []
for event in events:
    amount = len(event["participants"])
    rows.append({
        "Titel": event["title"],
        "Dato": event["date"],
        "Tilmeldte": amount,
        "Ledige pladser": event["capacity"] - amount
    })

st.dataframe(rows)

# Hvis der ikke er nogen events, vis en besked og stop appen
if not events:
    st.info("Ingen events oprettet endnu. Opret et event i venstre side.")
    st.stop()

# ----- VÆLG EVENT -----
def find_event(event_id):
    for event in events:
        if event["id"] == event_id:
            return event
    return None

# Teksten i dropdown-menuen viser både titel og dato for hvert event
def event_label(event_id):
    e = find_event(event_id)
    return f"{e['title']} ({e['date']})"

event_ids = [event["id"] for event in events]
selected_id = st.selectbox("Vælg event", event_ids, format_func=event_label)
selected = find_event(selected_id)

st.write("Deltagere:", ", ".join(selected["participants"]))

# Eventet er fuldt, hvis antallet af deltagere er lig med kapaciteten
full = len(selected["participants"]) >= selected["capacity"]

# Personen er tilmeldt, hvis deres navn findes i listen over deltagere
already_signed_up = name in selected["participants"]

# ----- TILMELD EVENT -----
if st.button("Tilmeld", disabled=full or already_signed_up or not name):
    try:
        response = httpx.post(
            f"{API_URL}/events/{selected['id']}/signups",
            json={"name": name},
            timeout=2,
        )
        response.raise_for_status()
        st.rerun()
    except httpx.HTTPStatusError as e:
        st.error(f"Fejl: {e.response.json().get('error')}")
    except httpx.ConnectError:
        st.error("Kunne ikke oprette forbindelse til API'et. Er serveren kørende?")
    except httpx.TimeoutException:
        st.error("Forespørgslen tog for lang tid. Prøv igen senere.")

# ----- AFMELD EVENT -----
if st.button("Afmeld", disabled=not already_signed_up):
    try:
        response = httpx.delete(
            f"{API_URL}/events/{selected['id']}/signups/{name}",
            timeout=2,
        )
        response.raise_for_status()
        st.rerun()
    except httpx.HTTPStatusError as e:
        st.error(f"Fejl: {e.response.json().get('error')}")
    except httpx.ConnectError:
        st.error("Kunne ikke oprette forbindelse til API'et. Er serveren kørende?")
    except httpx.TimeoutException:
        st.error("Forespørgslen tog for lang tid. Prøv igen senere.")


