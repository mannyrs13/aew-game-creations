import streamlit as st
import random
from streamlit_local_storage import LocalStorage

st.set_page_config(
    page_title="AEW 16-Man Tournament GM",
    page_icon="🏆",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Premium AEW CSS Theme
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@800;900&display=swap');

.stApp {
    background-color: #0D0D0D;
    color: #FFFFFF;
}

h1, h2, h3, h4 {
    font-family: 'Montserrat', sans-serif !important;
    font-weight: 900 !important;
    letter-spacing: -0.5px;
}

.stButton > button {
    font-family: 'Montserrat', sans-serif !important;
    font-weight: 800 !important;
    border-radius: 6px !important;
    transition: all 0.15s ease-in-out !important;
}

.stButton > button:hover {
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(224, 183, 0, 0.25) !important;
}
</style>
""", unsafe_allow_html=True)

# Initialize Local Storage
localS = LocalStorage()
personal_best = localS.getItem("aew_tourney_pb")

# 3. EXPANDED & BALANCED SINGLES POOL DATABASE (DECEMBER 2026)
TOP_TIER_SINGLES = {
    "Will Ospreay": 97.5, "MJF": 97.0, "Kenny Omega": 97.0, "Jon Moxley": 96.0,
    "Kazuchika Okada": 96.0, "Swerve Strickland": 95.0, "Bryan Danielson": 95.0,
    "Zack Sabre Jr.": 94.0, "Shingo Takagi": 93.0, "Cope": 93.0,
    "Hangman Adam Page": 91.2, "Jay White": 90.5, "Christian Cage": 90.0, "Mistico": 90.0
}

UPPER_MIDCARD_SINGLES = {
    "Darby Allin": 89.0, "Claudio Castagnoli": 88.7, "Samoa Joe": 88.0, "Bobby Lashley": 88.0,
    "Ricochet": 87.8, "Chris Jericho": 87.0, "Orange Cassidy": 86.5, "Kyle Fletcher": 86.4,
    "Kota Ibushi": 86.0, "Bandido": 85.8, "Eddie Kingston": 85.5, "Konosuke Takeshita": 85.5,
    "Andrade El Idolo": 85.0, "Katsuyori Shibata": 85.0, "Ilja Dragunov": 85.0,
    "Gabe Kidd": 84.5, "Mark Briscoe": 83.8, "David Finlay": 83.8, "Kevin Knight": 83.0,
    "Jack Perry": 82.5, "Buddy Matthews": 82.5, "Mike Bailey": 82.0, "Josh Alexander": 82.0,
    "Rush": 82.0
}

MIDCARD_SINGLES = {
    "Juice Robinson": 82.5, "Roderick Strong": 82.3, "Wheeler Yuta": 82.3, "Trey Miguel": 82.0,
    "Ace Austin": 81.8, "Kofi": 81.0, "Zachary Wentz": 81.2, "Shelton Benjamin": 81.0,
    "Brody King": 81.0, "Clark Connors": 81.0, "Hook": 81.0, "Wardlow": 80.0,
    "Kyle O'Reilly": 80.0, "Dralistico": 80.0, "Mark Davis": 80.0, "Dustin Rhodes": 80.0,
    "Austin Creed": 80.0, "Hologram": 80.0, "Myron Reed": 79.5, "Sammy Guevara": 79.0,
    "Brian Cage": 79.0, "El Clon": 79.0, "Daniel Garcia": 78.0, "Lio Rush": 78.0,
    "Jake Doyle": 78.0, "Anthony Bowens": 78.0, "The Beast Mortos": 77.0, "Lance Archer": 77.0,
    "Trent Beretta": 76.0, "Scorpio Sky": 75.0, "Lee Johnson": 75.0, "Komander": 74.0,
    "Action Andretti": 71.0
}

# Merge complete database for match score lookups
RATINGS = {**TOP_TIER_SINGLES, **UPPER_MIDCARD_SINGLES, **MIDCARD_SINGLES}

def get_shuffled_roster():
    # Randomly select a balanced mix for each tournament:
    # 4 Top Stars + 8 Upper Midcarders + 4 Midcarders = 16 Total
    top_picks = random.sample(list(TOP_TIER_SINGLES.keys()), 4)
    upper_picks = random.sample(list(UPPER_MIDCARD_SINGLES.keys()), 8)
    mid_picks = random.sample(list(MIDCARD_SINGLES.keys()), 4)

    full_pool = top_picks + upper_picks + mid_picks
    random.shuffle(full_pool)
    return full_pool

def calc_match_score(p1, p2):
    s1 = RATINGS.get(p1, 75.0)
    s2 = RATINGS.get(p2, 75.0)
    base = (s1 + s2) / 2.0
    var = random.uniform(-2.0, 4.0)
    return min(100.0, max(0.0, base + var))

# Initialize Session State
if "tourney_init" not in st.session_state:
    st.session_state.r16 = [None] * 16
    st.session_state.qf = [None] * 8
    st.session_state.sf = [None] * 4
    st.session_state.finals = [None] * 2
    st.session_state.champion = None

    st.session_state.scores_r16 = [0.0] * 8
    st.session_state.scores_qf = [0.0] * 4
    st.session_state.scores_sf = [0.0] * 2
    st.session_state.score_finals = 0.0

    st.session_state.draft_pool = get_shuffled_roster()
    st.session_state.draft_index = 0
    st.session_state.current_draw = st.session_state.draft_pool[0]
    st.session_state.draft_complete = False
    st.session_state.tourney_init = True

def draw_next_wrestler():
    st.session_state.draft_index += 1
    if st.session_state.draft_index < len(st.session_state.draft_pool):
        st.session_state.current_draw = st.session_state.draft_pool[st.session_state.draft_index]
    else:
        st.session_state.current_draw = None
        st.session_state.draft_complete = True

def reset_tournament():
    st.session_state.r16 = [None] * 16
    st.session_state.qf = [None] * 8
    st.session_state.sf = [None] * 4
    st.session_state.finals = [None] * 2
    st.session_state.champion = None

    st.session_state.scores_r16 = [0.0] * 8
    st.session_state.scores_qf = [0.0] * 4
    st.session_state.scores_sf = [0.0] * 2
    st.session_state.score_finals = 0.0

    st.session_state.draft_pool = get_shuffled_roster()
    st.session_state.draft_index = 0
    st.session_state.current_draw = st.session_state.draft_pool[0]
    st.session_state.draft_complete = False

def cascade_reset(stage, slot_idx):
    if stage == "qf":
        removed = st.session_state.qf[slot_idx]
        st.session_state.qf[slot_idx] = None
        st.session_state.scores_r16[slot_idx] = 0.0
        if removed:
            sf_idx = slot_idx // 2
            if st.session_state.sf[sf_idx] == removed:
                cascade_reset("sf", sf_idx)
    elif stage == "sf":
        removed = st.session_state.sf[slot_idx]
        st.session_state.sf[slot_idx] = None
        st.session_state.scores_qf[slot_idx] = 0.0
        if removed:
            final_idx = slot_idx // 2
            if st.session_state.finals[final_idx] == removed:
                cascade_reset("finals", final_idx)
    elif stage == "finals":
        removed = st.session_state.finals[slot_idx]
        st.session_state.finals[slot_idx] = None
        st.session_state.scores_sf[slot_idx] = 0.0
        if removed and st.session_state.champion == removed:
            st.session_state.champion = None
            st.session_state.score_finals = 0.0

def handle_click(stage, idx):
    if not st.session_state.draft_complete:
        if stage == "r16" and st.session_state.current_draw:
            if st.session_state.r16[idx] is None:
                st.session_state.r16[idx] = st.session_state.current_draw
                if None not in st.session_state.r16:
                    st.session_state.current_draw = None
                    st.session_state.draft_complete = True
                else:
                    draw_next_wrestler()
        return

    if stage == "r16":
        match_idx = idx // 2
        p1 = st.session_state.r16[match_idx * 2]
        p2 = st.session_state.r16[match_idx * 2 + 1]
        clicked = st.session_state.r16[idx]
        if p1 and p2 and clicked:
            if st.session_state.qf[match_idx] == clicked:
                cascade_reset("qf", match_idx)
            else:
                cascade_reset("qf", match_idx)
                st.session_state.qf[match_idx] = clicked
                st.session_state.scores_r16[match_idx] = calc_match_score(p1, p2)

    elif stage == "qf":
        match_idx = idx // 2
        p1 = st.session_state.qf[match_idx * 2]
        p2 = st.session_state.qf[match_idx * 2 + 1]
        clicked = st.session_state.qf[idx]
        if p1 and p2 and clicked:
            if st.session_state.sf[match_idx] == clicked:
                cascade_reset("sf", match_idx)
            else:
                cascade_reset("sf", match_idx)
                st.session_state.sf[match_idx] = clicked
                st.session_state.scores_qf[match_idx] = calc_match_score(p1, p2)

    elif stage == "sf":
        match_idx = idx // 2
        p1 = st.session_state.sf[match_idx * 2]
        p2 = st.session_state.sf[match_idx * 2 + 1]
        clicked = st.session_state.sf[idx]
        if p1 and p2 and clicked:
            if st.session_state.finals[match_idx] == clicked:
                cascade_reset("finals", match_idx)
            else:
                cascade_reset("finals", match_idx)
                st.session_state.finals[match_idx] = clicked
                st.session_state.scores_sf[match_idx] = calc_match_score(p1, p2)

    elif stage == "finals":
        p1 = st.session_state.finals[0]
        p2 = st.session_state.finals[1]
        clicked = st.session_state.finals[idx]
        if p1 and p2 and clicked:
            if st.session_state.champion == clicked:
                st.session_state.champion = None
                st.session_state.score_finals = 0.0
            else:
                st.session_state.champion = clicked
                st.session_state.score_finals = calc_match_score(p1, p2)

st.title("AEW 16-Man Tournament GM")

with st.sidebar:
    st.header("🎮 Your GM Stats")
    if personal_best:
        try:
            st.metric(label="🏆 Best Tournament Grade", value=f"{float(personal_best):.1f} / 100")
        except ValueError:
            st.metric(label="🏆 Best Tournament Grade", value="No completed tournaments yet")
    else:
        st.metric(label="🏆 Best Tournament Grade", value="No completed tournaments yet")
    st.markdown("*(Your score is saved privately on this device)*")

st.markdown("---")

ctrl1, ctrl2 = st.columns([1, 3])
with ctrl1:
    if st.button("🚨 NEW TOURNAMENT", use_container_width=True, type="primary"):
        reset_tournament()
        st.rerun()
with ctrl2:
    if st.session_state.champion:
        all_scores = st.session_state.scores_r16 + st.session_state.scores_qf + st.session_state.scores_sf + [st.session_state.score_finals]
        avg_score = sum(all_scores) / len(all_scores)

        if not personal_best or avg_score > float(personal_best):
            localS.setItem("aew_tourney_pb", avg_score)
            st.balloons()
            st.success(f"🎉 NEW PERSONAL BEST! {st.session_state.champion.upper()} WINS! (Final Grade: {avg_score:.1f} / 100) 🎉")
        else:
            st.success(f"🏆 {st.session_state.champion.upper()} WINS THE TOURNAMENT! (Final Grade: {avg_score:.1f} / 100) 🏆")

    elif st.session_state.draft_complete:
        st.info("DRAFT COMPLETE! Click on match participants to advance winners.")
    elif st.session_state.current_draw:
        st.warning(f"**ON THE CLOCK:** :color[{st.session_state.current_draw}]{{foreground='#E0B700'}} (Click an empty R16 slot to place)")

st.markdown("---")

c0, c1, c2, c3, c4, c5, c6 = st.columns(7)

def render_btn(col, label, stage, idx, state_list, score_list=None):
    name = state_list[idx]

    if not st.session_state.draft_complete:
        if stage == "r16":
            btn_text = name if name else ("Place Here" if st.session_state.current_draw else label)
            btn_type = "secondary" if not name and not st.session_state.current_draw else "primary"
        else:
            btn_text = label
            btn_type = "secondary"
    else:
        if name:
            btn_text = f"{name} (⭐ {score_list[idx]:.1f})" if score_list and score_list[idx] > 0 else name
            btn_type = "primary"
        else:
            btn_text = label
            btn_type = "secondary"

    with col:
        if st.button(btn_text, key=f"{stage}_{idx}", use_container_width=True, type=btn_type):
            handle_click(stage, idx)
            st.rerun()

with c0:
    st.markdown("**Round of 16**")
    for i in range(8):
        render_btn(c0, f"Slot {i+1}", "r16", i, st.session_state.r16)
        if i % 2 == 1 and i != 7: st.write("")

with c1:
    st.markdown("**Quarterfinals**")
    st.write("")
    for i in range(4):
        render_btn(c1, "QF Slot", "qf", i, st.session_state.qf, st.session_state.scores_r16)
        if i != 3: st.write("")
        st.write("")

with c2:
    st.markdown("**Semifinals**")
    st.write("\n\n")
    for i in range(2):
        render_btn(c2, "SF Slot", "sf", i, st.session_state.sf, st.session_state.scores_qf)
        if i == 0: st.write("\n\n\n\n\n\n")

with c3:
    st.markdown("<h3 style='text-align: center; color: gold;'>FINALS</h3>", unsafe_allow_html=True)
    st.write("\n\n\n")
    render_btn(c3, "Finalist 1", "finals", 0, st.session_state.finals, st.session_state.scores_sf)
    st.markdown("<h4 style='text-align: center; color: gray;'>VS</h4>", unsafe_allow_html=True)
    render_btn(c3, "Finalist 2", "finals", 1, st.session_state.finals, st.session_state.scores_sf)

    st.write("\n\n")
    st.markdown("<h4 style='text-align: center;'>👑 CHAMPION 👑</h4>", unsafe_allow_html=True)
    if st.session_state.champion:
        st.button(f"{st.session_state.champion} (⭐ {st.session_state.score_finals:.1f})", key="champ_btn", type="primary", use_container_width=True)
    else:
        st.button("???", key="champ_btn_empty", disabled=True, use_container_width=True)

with c4:
    st.markdown("**Semifinals**")
    st.write("\n\n")
    for i in range(2, 4):
        render_btn(c4, "SF Slot", "sf", i, st.session_state.sf, st.session_state.scores_qf)
        if i == 2: st.write("\n\n\n\n\n\n")

with c5:
    st.markdown("**Quarterfinals**")
    st.write("")
    for i in range(4, 8):
        render_btn(c5, "QF Slot", "qf", i, st.session_state.qf, st.session_state.scores_r16)
        if i != 7: st.write("")
        st.write("")

with c6:
    st.markdown("**Round of 16**")
    for i in range(8, 16):
        render_btn(c6, f"Slot {i+9}", "r16", i, st.session_state.r16)
        if i % 2 == 1 and i != 15: st.write("")
