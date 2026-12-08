import streamlit as st
import random

# --- 1. PAGE SETUP ---
st.set_page_config(
    page_title="AEW PPV GM Sorter",
    page_icon="🏆",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. AEW UNIVERSE DATA & ROSTERS (DECEMBER 2026) ---
PPV_EVENTS = [
    "AEW Revolution", "AEW Dynasty", "AEW Double or Nothing",
    "AEW x NJPW Forbidden Door", "AEW All In", "AEW All Out",
    "AEW WrestleDream", "AEW Full Gear", "AEW Worlds End"
]
MATCH_COUNTS = [8, 9, 10]

MENS_ROSTER = [
    "Will Ospreay", "MJF", "Swerve Strickland", "Hangman Adam Page", "Kazuchika Okada", "Samoa Joe",
    "Darby Allin", "Eddie Kingston", "Jack Perry", "Orange Cassidy", "Mark Briscoe",
    "Daniel Garcia", "Konosuke Takeshita", "Ricochet", "Roderick Strong", "Claudio Castagnoli",
    "Kenny Omega", "Jon Moxley", "Kevin Knight", "Kyle Fletcher", "Shelton Benjamin", "Bobby Lashley",
    "Hologram", "Christian Cage", "Cope", "Buddy Matthews", "Brody King", "Sammy Guevara",
    "Katsuyori Shibata", "Jay White", "Juice Robinson", "Ace Austin", "David Finlay", "Clark Connors",
    "Hook", "The Beast Mortos", "Rush", "Dralistico", "Wardlow", "Chris Jericho",
    "Lio Rush", "Kyle O'Reilly", "Andrade El Idolo", "Brian Cage", "Lance Archer", "Wheeler Yuta",
    "Trent Beretta", "Action Andretti", "Komander", "Scorpio Sky", "Bandido", "Mike Bailey",
    "Lee Johnson", "Mark Davis", "Josh Alexander", "Jake Doyle", "El Clon", "Ilja Dragunov",
    "Anthony Bowens", "Dustin Rhodes", "Bryan Danielson", "Kota Ibushi", "Austin Creed", "Kofi",
    "Nick Wayne"
]

WOMENS_ROSTER = [
    "Mercedes Moné", "Thekla", "Hikaru Shida", "Jamie Hayter", "Toni Storm", "Britt Baker",
    "Kris Statlander", "Deonna Purrazzo", "Mina Shirakawa", "Athena", "Julia Hart", "Willow Nightingale",
    "Maya World", "Anna Jay", "Queen Aminata", "Kamille", "Serena Deeb", "Skye Blue", "Thunder Rosa",
    "Billie Starkz", "Red Velvet", "Harley Cameron", "Megan Bayne", "Zeuxis",
    "Diamante", "Penelope Ford", "Emi Sakura", "Lena Kross", "Alex Windsor",
    "Dani Luna", "Hyan", "Leila Grey", "Marina Shafir", "Nyla Rose", "Ruby Soho"
]

TAG_ROSTER = [
    "The Young Bucks", "FTR", "The Death Riders", "The Don Callis Family", "The Gunns", "The Hurt Syndicate",
    "Private Party", "The Outrunners", "Top Flight", "The Premier Athletes", "Brodido",
    "La Facción Ingobernable", "Motor City Machine Guns", "Dark Order", "Gates of Agony",
    "The Demand", "The Cut", "Cope & Christian", "Luchaexpress", "Los Titanes del Aire",
    "RPG Vice", "SkyFlight", "The Swirl", "The New Level", "Shane Taylor Promotions"
]

WOMENS_TAG_ROSTER = [
    "Divine Dominion", "Wrathlander", "Timeless Love Bombs", "Sisters of Sin",
    "The Brawling Birds", "M.I.T.", "Hyan & Maya World"
]

# Trios Roster (December 2026)
TRIOS_ROSTER = [
    "The Elite", "The Death Riders", "The Conglomeration", "The Hurt Syndicate", "The Don Callis Family",
    "Undisputed Kingdom", "Bang Bang Gang", "La Facción Ingobernable", "Dark Order",
    "The Rascalz", "Bullet Club War Dogs", "The Opps", "Top Flight & Action Andretti",
    "The Cut", "Triangle of Madness", "The Demand", "The Infantry"
]

CROSSOVER_MENS = [
    "Shingo Takagi", "Zack Sabre Jr.", "Hiromu Takahashi", "Hiroshi Tanahashi", "Yota Tsuji",
    "Tomohiro Ishii", "Gabe Kidd", "Hechicero", "Mistico", "Atlantis Jr.", "Mascara Dorada",
    "Volador Jr.", "Titan", "El Desperado"
]
CROSSOVER_WOMENS = ["Mayu Iwatani", "AZM", "Starlight Kid", "Momo Watanabe", "Persephone"]
CROSSOVER_TAG = ["TMDK", "Bishamon", "Guerreros Laguneros"]
CROSSOVER_TRIOS = ["TMDK", "Mistico, Volador Jr. & Atlantis Jr."]

BOOKING_FREQUENCY = {
    # Men's Singles
    "Jon Moxley": 5, "Kyle Fletcher": 5, "Konosuke Takeshita": 5, "Swerve Strickland": 5,
    "MJF": 5, "Hangman Adam Page": 5, "Kazuchika Okada": 5,
    "Claudio Castagnoli": 4, "Bandido": 4, "Mike Bailey": 4, "Kevin Knight": 4,
    "Mark Briscoe": 4, "Ricochet": 4, "Brody King": 4, "Orange Cassidy": 4,
    "Samoa Joe": 4, "Bobby Lashley": 4, "Shelton Benjamin": 4, "David Finlay": 4,
    "Ace Austin": 4, "Clark Connors": 4, "Nick Wayne": 4,
    "Daniel Garcia": 3, "Wheeler Yuta": 3, "Mark Davis": 3, "Josh Alexander": 3,
    "Jake Doyle": 3, "El Clon": 3, "Ilja Dragunov": 3, "Andrade El Idolo": 3,
    "Jay White": 3, "Juice Robinson": 3, "Jack Perry": 3, "The Beast Mortos": 3,
    "Lance Archer": 3, "Hook": 3, "Hologram": 3, "Rush": 3, "Buddy Matthews": 3,
    "Will Ospreay": 2, "Kenny Omega": 2, "Kota Ibushi": 2, "Cope": 2,
    "Christian Cage": 2, "Eddie Kingston": 2, "Darby Allin": 2, "Katsuyori Shibata": 2,
    "Roderick Strong": 2, "Dralistico": 2, "Wardlow": 2, "Lio Rush": 2,
    "Kyle O'Reilly": 2, "Brian Cage": 2, "Sammy Guevara": 2, "Trent Beretta": 2,
    "Action Andretti": 2, "Komander": 2, "Scorpio Sky": 2, "Lee Johnson": 2,
    "Anthony Bowens": 2, "Dustin Rhodes": 2, "Austin Creed": 2, "Kofi": 2,
    "Chris Jericho": 1, "Bryan Danielson": 1,

    # Women's Singles
    "Mercedes Moné": 5, "Toni Storm": 5, "Kris Statlander": 5, "Willow Nightingale": 5,
    "Jamie Hayter": 4, "Harley Cameron": 4, "Julia Hart": 4, "Skye Blue": 4,
    "Thekla": 4, "Alex Windsor": 4, "Megan Bayne": 4,
    "Mina Shirakawa": 3, "Athena": 3, "Queen Aminata": 3, "Lena Kross": 3, "Marina Shafir": 3,
    "Anna Jay": 2, "Billie Starkz": 2, "Dani Luna": 2, "Hyan": 2, "Leila Grey": 2,
    "Maya World": 2, "Red Velvet": 2, "Deonna Purrazzo": 2, "Serena Deeb": 2,
    "Kamille": 2, "Zeuxis": 2, "Diamante": 2, "Penelope Ford": 2, "Emi Sakura": 2,
    "Nyla Rose": 2, "Ruby Soho": 2,
    "Britt Baker": 1, "Hikaru Shida": 1, "Thunder Rosa": 1,

    # Men's Tag Teams
    "The Death Riders": 5, "The Don Callis Family": 5, "FTR": 5, "The Young Bucks": 5,
    "The Hurt Syndicate": 4, "Motor City Machine Guns": 4, "Brodido": 4, "The Cut": 4,
    "The Demand": 3, "Top Flight": 3, "The Gunns": 3, "The Outrunners": 3,
    "La Facción Ingobernable": 3, "Gates of Agony": 3, "Luchaexpress": 3,
    "Los Titanes del Aire": 3, "RPG Vice": 3, "Shane Taylor Promotions": 3,
    "Cope & Christian": 2, "The Swirl": 2, "The New Level": 2,
    "The Premier Athletes": 2, "Dark Order": 2,
    "Private Party": 1, "SkyFlight": 1,

    # Women's Tag Teams
    "Wrathlander": 4, "The Brawling Birds": 4, "Timeless Love Bombs": 4,
    "Divine Dominion": 3, "Sisters of Sin": 3, "M.I.T.": 3, "Hyan & Maya World": 3,

    # Trios
    "The Death Riders": 5, "The Don Callis Family": 5, "The Hurt Syndicate": 4,
    "The Opps": 4, "The Cut": 4, "Triangle of Madness": 4, "The Elite": 3,
    "The Conglomeration": 3, "The Rascalz": 3, "Bullet Club War Dogs": 3,
    "The Demand": 3, "Top Flight & Action Andretti": 3, "La Facción Ingobernable": 2,
    "Bang Bang Gang": 2, "Undisputed Kingdom": 2, "Dark Order": 2, "The Infantry": 2,

    # Crossovers
    "Zack Sabre Jr.": 3, "Shingo Takagi": 3, "Mistico": 3, "Hechicero": 3,
    "Hiromu Takahashi": 2, "Yota Tsuji": 2, "El Desperado": 2, "Tomohiro Ishii": 2,
    "Gabe Kidd": 2, "Volador Jr.": 2, "Atlantis Jr.": 2, "Mascara Dorada": 2,
    "Hiroshi Tanahashi": 1, "Titan": 1,
    "Mayu Iwatani": 3, "Starlight Kid": 3, "AZM": 2, "Momo Watanabe": 2, "Persephone": 2,
    "TMDK": 3, "Bishamon": 2, "Guerreros Laguneros": 2, "Mistico, Volador Jr. & Atlantis Jr.": 2
}

STAR_POWER_DB = {
    "Will Ospreay": 98, "MJF": 97, "Kenny Omega": 97, "Jon Moxley": 96, "Kazuchika Okada": 96,
    "Swerve Strickland": 95, "Zack Sabre Jr.": 94, "Shingo Takagi": 93, "Cope": 93, "Bryan Danielson": 95,
    "Christian Cage": 92, "Mistico": 92, "Hiromu Takahashi": 91, "Hiroshi Tanahashi": 90,
    "Hangman Adam Page": 90, "Jay White": 90, "Darby Allin": 89, "Samoa Joe": 88,
    "Bobby Lashley": 88, "Chris Jericho": 87, "Orange Cassidy": 87, "Tomohiro Ishii": 87,
    "Claudio Castagnoli": 86, "Hechicero": 86, "Yota Tsuji": 86, "Kota Ibushi": 86,
    "Eddie Kingston": 85, "Konosuke Takeshita": 85, "Andrade El Idolo": 85, "El Desperado": 85,
    "Ilja Dragunov": 85, "Ricochet": 84, "Katsuyori Shibata": 84, "Bandido": 84, "Gabe Kidd": 84,
    "Volador Jr.": 84, "Kyle Fletcher": 84, "Mark Briscoe": 83, "David Finlay": 83, "Jack Perry": 82,
    "Buddy Matthews": 82, "Rush": 82, "Atlantis Jr.": 82, "Mascara Dorada": 82, "Mike Bailey": 82,
    "Josh Alexander": 82, "Kevin Knight": 83, "Shelton Benjamin": 81, "Brody King": 81, "Hook": 81,
    "Ace Austin": 81, "Kofi": 81, "Nick Wayne": 81, "Roderick Strong": 80, "Juice Robinson": 80,
    "Wardlow": 80, "Kyle O'Reilly": 80, "Titan": 80, "Dralistico": 80, "Clark Connors": 80,
    "Mark Davis": 80, "Dustin Rhodes": 80, "Austin Creed": 80, "Sammy Guevara": 79,
    "Brian Cage": 79, "El Clon": 79, "Daniel Garcia": 78, "Wheeler Yuta": 78, "Lio Rush": 78,
    "Jake Doyle": 78, "Anthony Bowens": 78, "The Beast Mortos": 77, "Lance Archer": 77,
    "Trent Beretta": 76, "Hologram": 76, "Scorpio Sky": 75, "Lee Johnson": 75, "Komander": 74,
    "Action Andretti": 71,
    "Mercedes Moné": 96, "Toni Storm": 94, "Mayu Iwatani": 93, "Jamie Hayter": 92, "Britt Baker": 91,
    "Athena": 89, "Hikaru Shida": 88, "Willow Nightingale": 88, "Mina Shirakawa": 86, "Starlight Kid": 86,
    "Kris Statlander": 86, "Thunder Rosa": 85, "AZM": 85, "Julia Hart": 84, "Momo Watanabe": 84,
    "Deonna Purrazzo": 83, "Serena Deeb": 82, "Kamille": 80, "Persephone": 80, "Skye Blue": 79,
    "Megan Bayne": 81, "Queen Aminata": 80, "Billie Starkz": 76, "Thekla": 76,
    "Anna Jay": 75, "Zeuxis": 75, "Red Velvet": 74, "Emi Sakura": 74, "Maya World": 73, "Alex Windsor": 78,
    "Harley Cameron": 76, "Penelope Ford": 72, "Lena Kross": 75, "Diamante": 71,
    "Dani Luna": 74, "Hyan": 72, "Leila Grey": 73, "Marina Shafir": 77, "Nyla Rose": 76, "Ruby Soho": 78,
    "The Elite": 95, "The Young Bucks": 95, "FTR": 94, "The Death Riders": 94, "Timeless Love Bombs": 90,
    "The Hurt Syndicate": 89, "The Opps": 89, "Motor City Machine Guns": 88, "TMDK": 88, "Mistico, Volador Jr. & Atlantis Jr.": 88,
    "Bang Bang Gang": 87, "The Conglomeration": 86, "The Rascalz": 86, "Bullet Club War Dogs": 86,
    "Bishamon": 86, "The Don Callis Family": 85, "The Brawling Birds": 86, "Guerreros Laguneros": 85,
    "La Facción Ingobernable": 83, "The Gunns": 82, "Sisters of Sin": 82, "Undisputed Kingdom": 81, "Top Flight": 80,
    "Top Flight & Action Andretti": 79, "The Outrunners": 79, "Private Party": 78, "SkyFlight": 78,
    "The Cut": 85, "Brodido": 86, "Cope & Christian": 90, "Triangle of Madness": 84, "The Demand": 84,
    "Divine Dominion": 78, "Dark Order": 75, "The Premier Athletes": 74, "The Infantry": 75,
    "M.I.T.": 82, "Hyan & Maya World": 73, "Luchaexpress": 83, "Los Titanes del Aire": 78,
    "RPG Vice": 80, "The Swirl": 76, "The New Level": 80, "Shane Taylor Promotions": 77, "Gates of Agony": 76,
    "Wrathlander": 85
}

# --- 3. HIGH-VISIBILITY SCROLLBAR AEW THEME CSS ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@800;900&display=swap');

/* ENSURE MAIN STREAMLIT CONTAINERS ALLOW SCROLLING */
html, body, [data-testid="stAppViewContainer"], .stApp, [data-testid="stMain"] {
    overflow-y: auto !important;
}

/* HIGH-VISIBILITY NEON GOLD SCROLLBAR OVERRIDE */
::-webkit-scrollbar {
    width: 14px !important;
    height: 14px !important;
}
::-webkit-scrollbar-track {
    background: #111622 !important;
    border-left: 1px solid #2b384e !important;
}
::-webkit-scrollbar-thumb {
    background: #ffd700 !important;
    border-radius: 6px !important;
    border: 2px solid #111622 !important;
    box-shadow: 0 0 10px rgba(255, 215, 0, 0.8) !important;
}
::-webkit-scrollbar-thumb:hover {
    background: #ef4444 !important;
}

/* Page Spacing */
.block-container {
    padding-top: 2.5rem !important;
    padding-bottom: 3rem !important;
    max-width: 98% !important;
}

.stApp {
    background: radial-gradient(circle at center, #181d28 0%, #080a0e 100%) !important;
}

.aew-main-title {
    text-align: center;
    font-size: 2.8rem;
    font-weight: 900;
    color: #ffd700;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    margin-top: 5px !important;
    margin-bottom: 0.8rem;
    font-family: 'Impact', 'Montserrat', sans-serif;
    text-shadow: 0 0 20px rgba(255, 215, 0, 0.6), 0 0 35px rgba(255, 215, 0, 0.3);
}

.clock-banner {
    background: linear-gradient(90deg, #1e2638 0%, #2a344d 50%, #1e2638 100%);
    border: 2px solid #ffd700;
    border-radius: 10px;
    padding: 12px 20px;
    text-align: center;
    font-family: 'Montserrat', sans-serif;
    box-shadow: 0 0 20px rgba(255, 215, 0, 0.25);
    margin-bottom: 18px;
}

.clock-text {
    color: #ffd700;
    font-size: 1.15rem;
    font-weight: 900;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}

.clock-sub {
    color: #00ff66;
    font-weight: 800;
    font-size: 0.92rem;
    margin-left: 10px;
}

/* Active 'PLACE HERE' Metallic Gold Buttons */
div.stButton > button {
    width: 100% !important;
    background: linear-gradient(135deg, #ffd700 0%, #d4af37 100%) !important;
    color: #000000 !important;
    border: 1px solid #ffe566 !important;
    border-radius: 6px !important;
    padding: 0.55rem 0.2rem !important;
    font-weight: 900 !important;
    font-size: 0.85rem !important;
    font-family: 'Montserrat', sans-serif !important;
    letter-spacing: 0.04em !important;
    text-transform: uppercase !important;
    box-shadow: 0 4px 12px rgba(255, 215, 0, 0.3) !important;
    transition: all 0.15s ease-in-out !important;
}

div.stButton > button:hover {
    background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%) !important;
    color: #ffffff !important;
    border-color: #f87171 !important;
    box-shadow: 0 0 18px rgba(239, 68, 68, 0.6) !important;
    transform: scale(1.02);
}

/* Disabled / Gender Mismatch Slots */
div.stButton > button:disabled {
    background: #182030 !important;
    color: #52627a !important;
    border: 1px solid #2b384e !important;
    opacity: 0.55 !important;
    font-weight: 800 !important;
}

/* Placed Wrestler Cards */
.placed-slot {
    background: linear-gradient(180deg, #1e283d 0%, #111724 100%);
    border: 1px solid #2e3c59;
    border-left: 5px solid #00ff66;
    border-radius: 6px;
    padding: 10px 14px;
    color: #f1f5f9;
    font-weight: 800;
    font-size: 0.9rem;
    text-align: center;
    box-shadow: 0 4px 10px rgba(0, 0, 0, 0.5);
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #121824 !important;
    border: 1px solid #253147 !important;
    border-left: 4px solid #ffd700 !important;
    border-radius: 10px !important;
    padding: 12px 16px !important;
    margin-bottom: 14px !important;
}
</style>
""", unsafe_allow_html=True)

# --- 4. SESSION STATE INITIALIZATION ---
if "card_data" not in st.session_state:
    st.session_state.card_data = []
if "used_talent" not in st.session_state:
    st.session_state.used_talent = []
if "current_draw" not in st.session_state:
    st.session_state.current_draw = None
if "current_draw_type" not in st.session_state:
    st.session_state.current_draw_type = None
if "selected_ppv" not in st.session_state:
    st.session_state.selected_ppv = ""
if "is_fd" not in st.session_state:
    st.session_state.is_fd = False

# --- 5. HELPER FUNCTIONS ---
def get_slot_type(match_type):
    if "Women's World Tag" in match_type: return "Womens Tag"
    if "Women" in match_type or "TBS" in match_type: return "Womens Singles"
    if "World Tag Team" in match_type: return "Mens Tag"
    if "Trios" in match_type: return "Trios"
    if "Anarchy" in match_type: return "Mens Singles"
    return "Mens Singles"

def get_pool_for_type(slot_type, is_fd):
    if slot_type == "Womens Tag": return WOMENS_TAG_ROSTER
    if slot_type == "Womens Singles": return WOMENS_ROSTER + (CROSSOVER_WOMENS if is_fd else [])
    if slot_type == "Mens Tag": return TAG_ROSTER + (CROSSOVER_TAG if is_fd else [])
    if slot_type == "Trios": return TRIOS_ROSTER + (CROSSOVER_TRIOS if is_fd else [])
    return MENS_ROSTER + (CROSSOVER_MENS if is_fd else [])

def calc_score(slots):
    scores = [STAR_POWER_DB.get(s["filled"].replace(" (c)", ""), 75) for s in slots if s["filled"]]
    base = sum(scores) / len(scores) if scores else 75
    var = random.uniform(-2.0, 4.0)
    return min(100.0, max(0.0, base + var))

def auto_draw_next_talent():
    open_types = set()
    for m in st.session_state.card_data:
        for slot in m["slots"]:
            if slot["filled"] is None:
                open_types.add(slot["type"])

    if not open_types:
        st.session_state.current_draw = "CARD COMPLETE!"
        st.session_state.current_draw_type = None
        return

    chosen_type = random.choice(list(open_types))
    pool = get_pool_for_type(chosen_type, st.session_state.is_fd)
    avail = [t for t in pool if t not in st.session_state.used_talent]

    if avail:
        weights = [BOOKING_FREQUENCY.get(t, 2) for t in avail]
        drawn = random.choices(avail, weights=weights, k=1)[0]
        st.session_state.current_draw = drawn
        st.session_state.current_draw_type = chosen_type
        st.session_state.used_talent.append(drawn)
    else:
        st.session_state.current_draw = "Mystery Opponent"
        st.session_state.current_draw_type = chosen_type

def generate_skeleton():
    st.session_state.selected_ppv = random.choice(PPV_EVENTS)
    count = random.choice(MATCH_COUNTS)
    st.session_state.is_fd = "FORBIDDEN DOOR" in st.session_state.selected_ppv.upper()

    anchor_matches = ["AEW Women's World Championship", "AEW World Championship"]
    if "DOUBLE OR NOTHING" in st.session_state.selected_ppv.upper():
        anchor_matches.append("Anarchy in the Arena")

    pool = [
        "AEW World Tag Team Championship", "AEW Women's World Tag Team Championship",
        "AEW World Trios Championship", "AEW Continental Championship",
        "AEW International Championship", "AEW National Championship",
        "AEW TNT Championship", "AEW TBS Championship",
        "Men's Regular Match", "Women's Regular Match"
    ]

    if st.session_state.is_fd:
        pool.remove("Men's Regular Match")
        pool.remove("Women's Regular Match")
        pool.extend(["Men's Owen Hart Final", "Women's Owen Hart Final"])
    if "WORLDS END" in st.session_state.selected_ppv.upper():
        pool.remove("AEW Continental Championship")
        pool.append("Continental Classic Final")

    st.session_state.card_data = []
    for idx in range(count):
        matches_remaining = count - idx
        is_anchor = matches_remaining <= len(anchor_matches)
        raw_type = anchor_matches[-matches_remaining] if is_anchor else random.choice(pool)
        if not is_anchor:
            pool.remove(raw_type)

        if "Anarchy in the Arena" in raw_type:
            num_slots = random.choice([8, 10])
            stip = f"{num_slots}-Man"
        elif "Tag" in raw_type:
            stipulations = [("Standard", 2), ("3-Way", 3), ("4-Way", 4)]
            stip, num_slots = random.choices(stipulations, weights=[70, 20, 10])[0]
        elif "Trios" in raw_type:
            stipulations = [("Standard", 2), ("3-Way", 3)]
            stip, num_slots = random.choices(stipulations, weights=[80, 20])[0]
        else:
            stipulations = [("Standard", 2), ("Triple Threat", 3), ("Fatal 4-Way", 4)]
            stip, num_slots = random.choices(stipulations, weights=[70, 20, 10])[0]

        display_type = f"{raw_type} ({stip})" if stip != "Standard" else raw_type
        slot_type = get_slot_type(raw_type)

        slots = [{"id": i, "type": slot_type, "filled": None} for i in range(num_slots)]
        st.session_state.card_data.append({"id": idx, "type": display_type, "slots": slots, "score": 0.0})

    st.session_state.used_talent = []
    auto_draw_next_talent()
    st.rerun()

def place_talent(m_idx, s_idx):
    st.session_state.card_data[m_idx]["slots"][s_idx]["filled"] = st.session_state.current_draw

    slots = st.session_state.card_data[m_idx]["slots"]
    if all(s["filled"] is not None for s in slots):
        st.session_state.card_data[m_idx]["score"] = calc_score(slots)

    auto_draw_next_talent()
    st.rerun()

# --- 6. FLOATING MODAL POP-UP DIALOG ---
@st.dialog("🏆 FINAL CARD & SCORES")
def show_final_card_dialog():
    ppv_title = st.session_state.selected_ppv.upper()
    completed_scores = [m["score"] for m in st.session_state.card_data if m["score"] > 0]

    if len(completed_scores) == len(st.session_state.card_data) and len(st.session_state.card_data) > 0:
        avg_score = sum(completed_scores) / len(completed_scores)
        overall_summary = f"OVERALL EVENT SCORE: {avg_score:.1f} / 100"
    elif completed_scores:
        avg_score = sum(completed_scores) / len(completed_scores)
        overall_summary = f"CURRENT EVENT SCORE: {avg_score:.1f} / 100 (Incomplete Card)"
    else:
        overall_summary = "OVERALL EVENT SCORE: TBD (Incomplete Matches)"

    full_plain_text = f"=== {ppv_title} ===\n{overall_summary}\n\n"
    total_matches = len(st.session_state.card_data)

    anchor_matches = ["AEW Women's World Championship", "AEW World Championship"]
    if "DOUBLE OR NOTHING" in st.session_state.selected_ppv.upper():
        anchor_matches.append("Anarchy in the Arena")

    for i, match in enumerate(st.session_state.card_data):
        lbl_num = f"MATCH {i+1}"
        if i == total_matches - 1: lbl_num = "🌟 MAIN EVENT 🌟"
        elif i == total_matches - 2 and len(anchor_matches) >= 2: lbl_num = "⚔️ CO-MAIN EVENT ⚔️"
        elif i == total_matches - 3 and len(anchor_matches) == 3: lbl_num = "⚔️ CO-MAIN EVENT ⚔️"

        wrestlers = [s["filled"] if s["filled"] else "TBD" for s in match["slots"]]
        vs_string = " vs. ".join(wrestlers)
        score_text = f"{match['score']:.1f} / 100" if match["score"] > 0 else "Pending"

        full_plain_text += f"{lbl_num}\n{match['type']}\n{vs_string}\nScore: {score_text}\n\n"
        if i < total_matches - 1:
            full_plain_text += "───────────\n\n"

    st.markdown("<p style='color: #888888; font-size: 0.85rem;'>Select all and copy (Ctrl+C / Cmd+C):</p>", unsafe_allow_html=True)
    st.text_area("Final Card Export", value=full_plain_text, height=350, label_visibility="collapsed")

# --- 7. TOP HEADER & CONTROL PANEL ---
st.markdown('<div class="aew-main-title">🏟️ AEW PPV GM SORTER</div>', unsafe_allow_html=True)

col1, col2 = st.columns([1.5, 4])
with col1:
    btn_lbl = f"🚨 {st.session_state.selected_ppv.upper()}" if st.session_state.selected_ppv else "🚨 GENERATE CARD"
    if st.button(btn_lbl, type="primary"):
        generate_skeleton()

with col2:
    if st.session_state.current_draw:
        if st.session_state.current_draw == "CARD COMPLETE!":
            st.markdown("""
            <div class="clock-banner" style="border-color: #00ff66;">
                <span class="clock-text" style="color: #00ff66;">🎉 CARD COMPLETE! ALL MATCHES BOOKED.</span>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="clock-banner">
                <span class="clock-text">ON THE CLOCK: <span style="color:#ffffff;">{st.session_state.current_draw}</span></span>
                <span class="clock-sub">| TYPE: <span style="color:#ffd700;">{st.session_state.current_draw_type.upper()}</span></span>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="clock-banner">
            <span class="clock-text" style="color: #888888;">CLICK 'GENERATE CARD' TO BEGIN</span>
        </div>
        """, unsafe_allow_html=True)

# --- 8. MATCH CARD GRID ---
curr_draw = st.session_state.current_draw
curr_type = st.session_state.current_draw_type

for m_idx, match in enumerate(st.session_state.card_data):
    with st.container(border=True):
        score_txt = f"Score: {match['score']:.1f} / 100" if match['score'] > 0 else "Pending"
        st.markdown(f"""
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
            <h4 style="color: #ffd700; margin: 0; font-size: 1.15rem;">Match {m_idx + 1}: {match['type']}</h4>
            <span style="color: #00ff66; font-weight: 800; font-size: 0.95rem;">{score_txt}</span>
        </div>
        """, unsafe_allow_html=True)

        cols = st.columns(len(match["slots"]))
        for s_idx, slot in enumerate(match["slots"]):
            with cols[s_idx]:
                if slot["filled"]:
                    st.markdown(f'<div class="placed-slot">✅ {slot["filled"]}</div>', unsafe_allow_html=True)
                else:
                    is_valid = (curr_draw is not None) and (curr_draw != "CARD COMPLETE!") and (curr_type == slot["type"])
                    btn_text = "PLACE HERE" if is_valid else f"⛔ {slot['type'].upper()}"

                    if st.button(btn_text, key=f"btn_{m_idx}_{s_idx}", disabled=not is_valid):
                        place_talent(m_idx, s_idx)

# --- 9. VIEW FINAL CARD BUTTON & FLOATING MODAL POP-UP ---
if st.session_state.card_data:
    st.markdown("<br>", unsafe_allow_html=True)
    col_b1, col_b2, col_b3 = st.columns([1, 2, 1])
    with col_b2:
        if st.button("📋 VIEW FINAL CARD & SCORES", key="btn_view_final_card"):
            show_final_card_dialog()
