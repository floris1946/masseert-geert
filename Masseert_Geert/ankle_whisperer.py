import requests
import random
from datetime import datetime, date
from typing import List, Dict, Optional
from enum import Enum

# API Configuration
KLIPY_API_KEY = 'OrFDU9TKux7RyCFhG0WdpGcBKxVCGlDFM4YltgRlykfzvVNmLSYNqMQfG12SrdNL'
KLIPY_BASE_URL = 'https://api.klipy.com/api/v1'

# Dutch Rhyme Library
RHYME_LIBRARY = {
    'acute_warning': [
        'Sint zag Geert strompelen, verdrietig en klein,\\nRaak zijn enkel niet aan, het doet al genoeg pijn.\\nLeg ijs op het zwolletje, houd afstand en kijk,\\nEen foutje met kneden en hij huilt als een rijk.',
        'Geert ligt op de bank, watjes om z\\\'n teen,\\nEen zachte aanraking is al bijna te veel meteen.\\nKoud kompres erop, niet duwen als een gek,\\nHij is nu een baby, dus voorzichtig handelen en sparen.',
        'Sint zegt heel streng maar met liefde in \'t hart,\\nBehandel dit sneue gewrichtje met zorg en apart.\\nRust, hoog leggen en niet wrijven als een gek,\\nAnders rolt hij huilend van de bank op het dek.',
        'De enkel van Geert is een broos souvenirtje,\\nEen misplaatste beweging en hij jankt als een dierentje.\\nDus koelen, omarmen en absoluut niet wrijven,\\nLaat de pijn wegsmelten in plaats van te blijven.',
        'Sint fluistert zacht om paniek te voorkomen,\\nDeze enkel is kwetsbaar zoals pasgeboren bomen.\\nPak een ijszak erbij, doe vooral even niets,\\nWant één foute move en het wordt een drama met rietjes.'
    ],
    'sub_acute': [
        'Het is dag acht en de spanning is laag,\\nJe wrijft rustig rondjes, dat is wat ik graag vraa(g).\\nNiet spannend of stoer, gewoon netjes en braaf,\\nSaai maar goed, waardoor Geert blijft gaaf.',
        'De zwelling zakt, dus masseer met beleid,\\nGeen heldendaden, gewoon rustigheid.\\nHet voelt misschien suf, alsof je niets doet,\\nMaar deze saaie sessies doen alles weer goed.',
        'Sint geeuwt erbij want er gebeurt weinig geweld,\\nJij masseert zachtjes, precies wat Sint voorspelt.\\nHerhaal elke dag, steeds hetzelfde ritueel,\\nHet is saai maar effectief, en dat telt heel veel.',
        'De enkel voelt beter, maar nog niet paraat,\\nZacht rollen en duwen, zo gaat dit inderdaad.\\nBlijf rustig masseren, niets geks proberen,\\nSaai maar goed, zo zal hij sneller regenereren.',
        'Geert ligt stil, half slapend in bed,\\nJij wrijft ritmisch, precies zoals gezet.\\nGeen vuurwerk of tranen maar functioneel en klein,\\nDeze fases zijn saai maar bouwen kracht weer fijn.'
    ],
    'remodeling': [
        'De tijd van zachte handjes is nu voorbij,\\nGeert gaat gillen, en dat maakt jou blij.\\nDruk diep in het weefsel, laat littekens breken,\\nNo Pain No Gain, Sint heeft gesproken, niet steken.',
        'Geert denkt dat hij rust krijgt, maar nee mijn vriend,\\nJe duwt nu hard zodat hij weer loopt als een wind.\\nTranen zijn welkom, schreeuwen mag altijd,\\nPijn is vooruitgang, dat is de waarheid.',
        'Sint roept als sergeant, bereid je maar voor,\\nVandaag is er geen genade, je duwt door en door.\\nKraak dat weefsel en laat hem spugen van pijn,\\nWant morgen zal hij sterker en mobieler zijn.',
        'Geen zielige kreuntjes maar pure strijd,\\nJij masseert als een beul die geen tijd verspilt, altijd.\\nBreek alle blokkades alsof het koek is,\\nHarder is beter, dat is nu de focus.',
        'Geert vraagt om pauze, maar Sint zegt nee,\\nDuik in dat gewricht met hart en idee.\\nDruk diep, draai sterk, laat hem vloeken vol kracht,\\nVandaag is het hel, morgen loopt hij weer zacht.'
    ]
}

# Technical Rhymes Library
TECHNICAL_RHYMES = {
    'acute_steps': [
        ['Laat het gebied rusten, geen enkele toets', 'Leg ijs op het letsel, het helpt tegen de vloed', 'Houd het been omhoog, zwelling gaat naar de sloot', 'Voer zachte effleurage uit, voel nooit een stoot', 'Vermijd elke druk die pijn veroorzaakt, het is geen genot'],
        ['Absolute rust, het weefsel moet herstellen snel', 'IJscompressie aanbrengen, telkens tien minuten wel', 'Verhoog het been, laat de zwelling verdwijnen', 'Zachtjes wrijven, laat de druk niet verschijnen', 'Stop bij pijn, observeer nauwkeurig elke cellenbelijn'],
        ['Rust is de sleutel, laat het letsel even zijn', 'Koel het gebied, het werkt beter dan schijn', 'Houd het been omhoog, dat vermindert zwelling goed', 'Masseer heel zacht, vermijd elke zwaardere gemoed', 'Stop onmiddellijk bij pijn, zo blijft herstel in nood']
    ],
    'sub_acute_steps': [
        ['Start met een warming-up, zacht en klein', 'Gebruik lichte TFM, pijn moet er niet zijn', 'Focus op kuit, scheen en voet heel precies', 'Houd de druk licht, het herstel is je service', 'Masseer 15 tot 20 minuten, dat is wijs', 'Observeer tolerantie, pas aan met beleid en prijs'],
        ['Warming-up van omliggende spieren, dat is slim', 'Voer zachte frictie uit, behandel hem met een glim', 'Richt je op voet, scheen en kuit secuur', 'Lichte druk is voldoende, vermijd elk avontuur', 'Blijf 15 tot 20 minuten, ritme is je vriend', 'Controleer pijn en tolerantie, zodat herstel begint'],
        ['Zachtjes opwarmen, spieren los en fijn', 'Transversale frictie, het letsel moet zacht zijn', 'Omringende structuren behandelen met precisie', 'Druk licht houden, geen pijn in de missie', 'Masseer 15-20 minuten, consistentie telt mee', 'Pas intensiteit aan, zodat het weefsel oké']
    ],
    'remodeling_steps': [
        ['Warm het been op, spieren los en sterk', 'Voer diepe TFM uit, laat littekens merken werk', 'Breek verklevingen en bindweefsel met kracht', 'Pas diepe weefseltechniek toe, het is op de juiste pracht', 'Stretchen en ROM-oefeningen volgen daarna', '20-30 minuten, verhoog intensiteit van na', 'Observeer pijn en spierreacties nauw', 'Combineer massage met actief herstel, dat is jouw bouw'],
        ['Begin met warming-up, spieren los en fijn', 'Diepe frictie op littekens, zo moet het zijn', 'Doorbreek verklevingen, bindweefsel zacht en sterk', 'Gebruik diepe massage, zodat herstel werkt', 'Stretchen en bewegen, ROM mag niet ontbreken', '20 tot 30 minuten, verhoog de druk naar tekenen', 'Let op pijn en tolerantie bij elke stap', 'Activeer spieren functioneel, dat is je hap'],
        ['Opwarmen eerst, voor spieren en pezen', 'Agressieve TFM, littekenweefsel laten genezen', 'Diepe weefseltechniek, doorbreek elke barrière', 'Focus op bindweefsel, hard maar niet te zeer', 'Integreer stretchen en ROM, beweeg elke dag', '20-30 minuten, verhoog de druk naar draag', 'Controleer pijn, spierreacties en tempo', 'Combineer massage met actief herstel, dat is demo']
    ]
}

def get_klipy_gif(search_term: str) -> str:
    """
    Fetch a GIF URL from the Klipy API based on a search term.
    The search term must always include the word 'massage'.

    Args:
        search_term: The term to search for in the GIF database

    Returns:
        URL of a random GIF matching the search term or fallback GIF
    """
    # Update search term to always include 'massage'
    massage_search_term = f"{search_term} massage"

    # Construct the URL
    url = f"{KLIPY_BASE_URL}/{KLIPY_API_KEY}/gifs/search"

    # Set up parameters
    params = {
        'q': massage_search_term,
        'per_page': 10,
        'page': random.randint(1, 5)
    }

    try:
        # Make the GET request
        response = requests.get(url, params=params)
        response.raise_for_status()  # Raise an exception for bad status codes

        # Parse the JSON response
        data = response.json()

        # Extract the list of GIFs from the nested 'data.data' field (since data contains pagination info)
        gifs_list = data.get('data', {}).get('data', [])

        if not gifs_list:
            print(f"No GIFs found for search term: {massage_search_term}")
            return "https://media.giphy.com/media/3o7TKsQ8UQ1h2nQj4E/giphy.gif"  # Fallback massage GIF

        # Pick a random item from the list
        random_gif = random.choice(gifs_list)

        # Attempt to get the image URL from the correct structure (file.hd.gif.url)
        gif_url = random_gif.get('file', {}).get('hd', {}).get('gif', {}).get('url')

        if not gif_url:
            # Try alternative structure
            gif_url = random_gif.get('url') or random_gif.get('images', {}).get('original', {}).get('url')

        if not gif_url:
            print(f"Could not extract URL from GIF data: {random_gif}")
            return "https://media.giphy.com/media/3o7TKsQ8UQ1h2nQj4E/giphy.gif"  # Fallback massage GIF

        return gif_url

    except requests.exceptions.RequestException as e:
        print(f"Error fetching GIF for '{massage_search_term}': {e}")
        return "https://media.giphy.com/media/3o7TKsQ8UQ1h2nQj4E/giphy.gif"  # Fallback massage GIF
    except KeyError as e:
        print(f"Key error when parsing response for '{massage_search_term}': {e}")
        return "https://media.giphy.com/media/3o7TKsQ8UQ1h2nQj4E/giphy.gif"  # Fallback massage GIF
    except Exception as e:
        print(f"Unexpected error fetching GIF for '{massage_search_term}': {e}")
        return "https://media.giphy.com/media/3o7TKsQ8UQ1h2nQj4E/giphy.gif"  # Fallback massage GIF


# Data Models
class MassageLogEntry:
    """
    Represents a single massage log entry in the Ankle Whisperer app.
    """
    def __init__(
        self,
        date: date,
        duration_minutes: int,
        status_input: str,
        prescription_used: str,
        geert_rating: int,
        notes: str = ""
    ):
        self.date = date
        self.duration_minutes = duration_minutes
        self.status_input = status_input
        self.prescription_used = prescription_used
        self.geert_rating = geert_rating
        self.notes = notes

    def __str__(self) -> str:
        return f"MassageLogEntry({self.date}, {self.duration_minutes}min, Rating: {self.geert_rating})"


class UserProfile:
    """
    Represents a user profile in the Ankle Whisperer app.
    """
    def __init__(self, recovery_start_date: date, unlocked_badges: List[str] = None):
        self.recovery_start_date = recovery_start_date
        self.unlocked_badges = unlocked_badges if unlocked_badges is not None else []

    def add_badge(self, badge: str):
        """Add a badge to the user's profile if not already unlocked."""
        if badge not in self.unlocked_badges:
            self.unlocked_badges.append(badge)

    def __str__(self) -> str:
        return f"UserProfile(start_date={self.recovery_start_date}, badges={len(self.unlocked_badges)})"


def generate_prescription(pain_level: str, swelling_level: str, days_since_injury: int) -> Dict[str, str]:
    """
    Generate a massage prescription based on pain level, swelling level, and days_since_injury.
    All output is in Dutch and prescriptions follow a rhyme format from the dynamic library with rhyming technical steps.

    Args:
        pain_level: 'low', 'moderate', or 'high'
        swelling_level: 'none', 'mild', or 'significant'
        days_since_injury: Number of days since the injury occurred

    Returns:
        Dictionary containing title, phase_description (from rhyme library), prescription steps (from rhyming technical steps), and gif_url
    """
    # Check for acute phase (Days 1-7)
    if 1 <= days_since_injury <= 7:
        # If high pain or significant swelling, recommend no direct massage
        if pain_level == 'high' or swelling_level == 'significant':
            search_term = random.choice(['painful massage', 'massage fail'])
            gif_url = get_klipy_gif(search_term)
            # Select a random rhyme from the acute_warning library for phase description
            selected_rhyme = random.choice(RHYME_LIBRARY['acute_warning'])
            # Select a random rhyme set from the technical rhymes library for prescription steps
            selected_prescription = random.choice(TECHNICAL_RHYMES['acute_steps'])
            return {
                "title": "Fase 1: Rust & IJs",
                "phase_description": selected_rhyme,
                "prescription": selected_prescription,
                "gif_url": gif_url
            }
        else:
            search_term = random.choice(['relaxing massage'])
            gif_url = get_klipy_gif(search_term)
            # Select a random rhyme from the sub_acute library for phase description
            selected_rhyme = random.choice(RHYME_LIBRARY['sub_acute'])
            # Select a random rhyme set from the technical rhymes library for prescription steps
            selected_prescription = random.choice(TECHNICAL_RHYMES['acute_steps'])
            return {
                "title": "Fase 1: Rust & IJs",
                "phase_description": selected_rhyme,
                "prescription": selected_prescription,
                "gif_url": gif_url
            }

    # Check for sub-acute phase (Days 8-28)
    elif 8 <= days_since_injury <= 28:
        # If pain level is high, return an abort message
        if pain_level == 'high':
            search_term = random.choice(['painful massage', 'massage fail'])
            gif_url = get_klipy_gif(search_term)
            # Select a random rhyme from the acute_warning library for phase description
            selected_rhyme = random.choice(RHYME_LIBRARY['acute_warning'])
            # Select a random rhyme set from the technical rhymes library for prescription steps
            selected_prescription = random.choice(TECHNICAL_RHYMES['sub_acute_steps'])
            return {
                "title": "STOP! Waarschuwing",
                "phase_description": selected_rhyme,
                "prescription": selected_prescription,
                "gif_url": gif_url
            }
        else:
            search_term = random.choice(['relaxing massage'])
            gif_url = get_klipy_gif(search_term)
            # Select a random rhyme from the sub_acute library for phase description
            selected_rhyme = random.choice(RHYME_LIBRARY['sub_acute'])
            # Select a random rhyme set from the technical rhymes library for prescription steps
            selected_prescription = random.choice(TECHNICAL_RHYMES['sub_acute_steps'])
            return {
                "title": "Fase 2: Voorzichtig Kneden",
                "phase_description": selected_rhyme,
                "prescription": selected_prescription,
                "gif_url": gif_url
            }

    # Check for remodeling phase (Day 29+)
    elif days_since_injury >= 29:
        # If pain level is high, return an abort message
        if pain_level == 'high':
            search_term = random.choice(['painful massage', 'massage fail'])
            gif_url = get_klipy_gif(search_term)
            # Select a random rhyme from the acute_warning library for phase description
            selected_rhyme = random.choice(RHYME_LIBRARY['acute_warning'])
            # Select a random rhyme set from the technical rhymes library for prescription steps
            selected_prescription = random.choice(TECHNICAL_RHYMES['remodeling_steps'])
            return {
                "title": "STOP! Waarschuwing",
                "phase_description": selected_rhyme,
                "prescription": selected_prescription,
                "gif_url": gif_url
            }
        else:
            search_term = random.choice(['deep tissue massage', 'intense massage'])
            gif_url = get_klipy_gif(search_term)
            # Select a random rhyme from the remodeling library for phase description
            selected_rhyme = random.choice(RHYME_LIBRARY['remodeling'])
            # Select a random rhyme set from the technical rhymes library for prescription steps
            selected_prescription = random.choice(TECHNICAL_RHYMES['remodeling_steps'])
            return {
                "title": "Fase 3: De Marteling",
                "phase_description": selected_rhyme,
                "prescription": selected_prescription,
                "gif_url": gif_url
            }

    # Handle edge case where days_since_injury is negative
    else:
        gif_url = get_klipy_gif("confused")
        # Use an acute warning rhyme for invalid input
        selected_rhyme = random.choice(RHYME_LIBRARY['acute_warning'])
        # Select a random rhyme set from the technical rhymes library for prescription steps
        selected_prescription = random.choice(TECHNICAL_RHYMES['acute_steps'])
        return {
            "title": "Ongeldige invoer",
            "phase_description": selected_rhyme,
            "prescription": selected_prescription,
            "gif_url": gif_url
        }


def check_for_badges(log_entries: List[MassageLogEntry]) -> Dict[str, any]:
    """
    Check for unlocked badges based on massage log entries.
    All badge names are in Dutch.

    Args:
        log_entries: List of all massage log entries

    Returns:
        Dictionary containing list of newly unlocked badge names and associated GIFs
    """
    newly_unlocked_badges = []
    badge_gifs = {}

    # Badge: De Plichtsgetrouwe Patiënt - 5 consecutive days of logs where every entry has geert_rating >= 4
    if len(log_entries) >= 5:
        # Get all unique dates and sort them
        unique_dates = sorted(list(set([entry.date for entry in log_entries])))

        # Check every sequence of 5 consecutive dates
        for i in range(len(unique_dates) - 4):
            potential_consecutive_dates = unique_dates[i:i+5]

            # Check if these dates are actually consecutive
            is_truly_consecutive = True
            for j in range(1, 5):
                if (potential_consecutive_dates[j] - potential_consecutive_dates[j-1]).days != 1:
                    is_truly_consecutive = False
                    break

            if is_truly_consecutive:
                # Get all entries for these 5 consecutive dates
                entries_for_these_dates = [entry for entry in log_entries if entry.date in potential_consecutive_dates]

                # Check if we have entries for all 5 days and all have rating >= 4
                if len(entries_for_these_dates) >= 5:
                    # Group entries by date to make sure each day has high rating
                    from collections import defaultdict
                    entries_by_date = defaultdict(list)
                    for entry in entries_for_these_dates:
                        entries_by_date[entry.date].append(entry)

                    # Check each consecutive day has at least one entry with rating >= 4
                    all_days_meet_criteria = True
                    for check_date in potential_consecutive_dates:
                        day_entries = entries_by_date[check_date]
                        if not day_entries or not any(entry.geert_rating >= 4 for entry in day_entries):
                            all_days_meet_criteria = False
                            break

                    if all_days_meet_criteria and "De Plichtsgetrouwe Patiënt" not in newly_unlocked_badges:
                        newly_unlocked_badges.append("De Plichtsgetrouwe Patiënt")
                        badge_gifs["De Plichtsgetrouwe Patiënt"] = get_klipy_gif(random.choice(["massage funny"]))
                        break  # Found a valid sequence, no need to check further

    # Badge: De IJs-Koning - 3 separate logs that mention 'Ice', 'Compression', or 'Elevation' in status_input or notes
    rice_mentions = 0
    for entry in log_entries:
        status_notes = f"{entry.status_input} {entry.notes}".lower()
        # Check for variations of RICE terms
        has_ice = 'ice' in status_notes
        has_compression = 'compression' in status_notes or 'compress' in status_notes
        has_elevation = 'elevation' in status_notes or 'elevate' in status_notes or 'elevated' in status_notes

        if has_ice or has_compression or has_elevation:
            rice_mentions += 1

    if rice_mentions >= 3 and "De IJs-Koning" not in newly_unlocked_badges:
        newly_unlocked_badges.append("De IJs-Koning")
        badge_gifs["De IJs-Koning"] = get_klipy_gif(random.choice(["massage funny"]))

    # Badge: De Beul van de Bank - 3 logs where prescription_used contains 'Aggressive TFM' AND average geert_rating for those entries is exactly 5
    tfm_entries = [entry for entry in log_entries
                   if 'Aggressive TFM' in entry.prescription_used or 'aggressive tfm' in entry.prescription_used.lower()]

    if len(tfm_entries) >= 3:
        tfm_ratings = [entry.geert_rating for entry in tfm_entries]
        avg_tfm_rating = sum(tfm_ratings) / len(tfm_ratings)
        if avg_tfm_rating == 5.0 and "De Beul van de Bank" not in newly_unlocked_badges:
            newly_unlocked_badges.append("De Beul van de Bank")
            badge_gifs["De Beul van de Bank"] = get_klipy_gif(random.choice(["massage funny"]))

    return {
        "badges": newly_unlocked_badges,
        "gif_urls": badge_gifs
    }


def get_compliance_summary(log_entries: List[MassageLogEntry]) -> Dict[str, float]:
    """
    Calculate compliance summary including total logged massages and average Geert rating.

    Args:
        log_entries: List of all massage log entries

    Returns:
        Dictionary containing total_massages and average_geert_rating
    """
    total_massages = len(log_entries)

    if total_massages == 0:
        average_geert_rating = 0.0
    else:
        total_ratings = sum(entry.geert_rating for entry in log_entries)
        average_geert_rating = total_ratings / total_massages

    return {
        "total_massages": total_massages,
        "average_geert_rating": round(average_geert_rating, 2)
    }


# Example data initialization for demonstration
if __name__ == "__main__":
    from datetime import timedelta

    # Create sample user profile
    user_profile = UserProfile(
        recovery_start_date=date.today() - timedelta(days=10),
        unlocked_badges=["Eerste Stappen"]
    )

    # Create sample massage log entries
    today = date.today()
    log_entries = [
        MassageLogEntry(
            date=today - timedelta(days=5),
            duration_minutes=15,
            status_input="Lichte ongemak, minimale zwelling",
            prescription_used="Fase 1: Rust & IJs met zachte aanraking",
            geert_rating=4,
            notes="Voelde zich beter na sessie, ijs gebruikt zoals aanbevolen"
        ),
        MassageLogEntry(
            date=today - timedelta(days=4),
            duration_minutes=20,
            status_input="Verminderde pijn, geen zwelling",
            prescription_used="Fase 2: Voorzichtig Kneden met dwarsvezelfrictie",
            geert_rating=5,
            notes="Goede vooruitgang, warme doek toegevoegd"
        ),
        MassageLogEntry(
            date=today - timedelta(days=3),
            duration_minutes=18,
            status_input="Stijfheid in de ochtend",
            prescription_used="Fase 2: Voorzichtig Kneden met weefselwerk",
            geert_rating=3,
            notes="Ijs toepassing na sessie"
        ),
        MassageLogEntry(
            date=today - timedelta(days=2),
            duration_minutes=22,
            status_input="Veel verbeterde mobiliteit",
            prescription_used="Fase 2: Voorzichtig Kneden",
            geert_rating=5,
            notes="Consistent met warme doek en zachte technieken"
        ),
        MassageLogEntry(
            date=today - timedelta(days=1),
            duration_minutes=25,
            status_input="Voel me sterk",
            prescription_used="Fase 2: Voorzichtig Kneden met bewegingoefeningen",
            geert_rating=5,
            notes="Begin weer te voelen zoals mijn oude zelf"
        ),
        MassageLogEntry(
            date=today,
            duration_minutes=30,
            status_input="Geweldig vooruitgang",
            prescription_used="Fase 3: De Marteling met agressieve TFM",
            geert_rating=5,
            notes="Diepe weefselarbeid voelt goed"
        )
    ]

    # Example: Generate a prescription
    print("Gegenereerde voorschrift:")
    prescription = generate_prescription(pain_level="moderate",
                                       swelling_level="mild",
                                       days_since_injury=15)
    print(f"Titel: {prescription['title']}")
    print(f"Fase: {prescription['phase_description']}")
    print(f"GIF URL: {prescription.get('gif_url', 'N/A')}")
    print("Stappen:")
    for step in prescription['prescription']:
        print(f"  - {step}")
    print()

    # Example: Check for badges
    print("Controleren op badges...")
    badges_result = check_for_badges(log_entries)
    new_badges = badges_result["badges"]
    badge_gifs = badges_result["gif_urls"]
    print(f"Nieuw ontgrendelde badges: {new_badges}")
    for badge, gif_url in badge_gifs.items():
        print(f"  {badge}: {gif_url}")
    print()

    # Example: Get compliance summary
    print("Nalevingsoverzicht:")
    summary = get_compliance_summary(log_entries)
    print(f"Totaal aantal geboekte massages: {summary['total_massages']}")
    print(f"Geert gemiddelde rating: {summary['average_geert_rating']}")
    print()

    # Example: Generate another prescription for acute phase with high pain
    print("Gegenereerde voorschrift voor acuut stadium met hoge pijn:")
    acute_prescription = generate_prescription(pain_level="high",
                                             swelling_level="significant",
                                             days_since_injury=3)
    print(f"Titel: {acute_prescription['title']}")
    print(f"Fase: {acute_prescription['phase_description']}")
    print(f"GIF URL: {acute_prescription.get('gif_url', 'N/A')}")
    print("Stappen:")
    for step in acute_prescription['prescription']:
        print(f"  - {step}")
    print()

    # Example: Generate prescription for remodeling phase
    print("Gegenereerde voorschrift voor hermodelingsfase:")
    remodeling_prescription = generate_prescription(pain_level="low",
                                                  swelling_level="none",
                                                  days_since_injury=45)
    print(f"Titel: {remodeling_prescription['title']}")
    print(f"Fase: {remodeling_prescription['phase_description']}")
    print(f"GIF URL: {remodeling_prescription.get('gif_url', 'N/A')}")
    print("Stappen:")
    for step in remodeling_prescription['prescription']:
        print(f"  - {step}")