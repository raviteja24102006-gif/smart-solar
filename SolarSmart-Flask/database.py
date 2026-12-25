import os, sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "solarsmart.db")

def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def query_all(sql):
    with connect() as conn:
        return conn.execute(sql).fetchall()

def init_db():
    with connect() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS companies (id INTEGER PRIMARY KEY, name TEXT, focus TEXT, website TEXT, note TEXT);
        CREATE TABLE IF NOT EXISTS subsidies (id INTEGER PRIMARY KEY, state TEXT UNIQUE, programme TEXT, support TEXT, eligibility TEXT, application TEXT, source_url TEXT, checked_on TEXT);
        """)
        if not conn.execute("SELECT 1 FROM companies LIMIT 1").fetchone():
            conn.executemany("INSERT INTO companies(name,focus,website,note) VALUES(?,?,?,?)", COMPANIES)
        if not conn.execute("SELECT 1 FROM subsidies LIMIT 1").fetchone():
            conn.executemany("INSERT INTO subsidies(state,programme,support,eligibility,application,source_url,checked_on) VALUES(?,?,?,?,?,?,?)", SUBSIDIES)

COMPANIES = [
 ("Tata Power Solar", "Modules, EPC & residential rooftop", "https://www.tatapowersolar.com", "Compare local authorised installation options."),
 ("Waaree Energies", "Solar modules & rooftop solutions", "https://www.waaree.com", "Confirm product warranty and installer registration."),
 ("Vikram Solar", "PV modules & EPC", "https://www.vikramsolar.com", "Ask for current module datasheets."),
 ("Adani Solar", "Indian PV manufacturing", "https://www.adanisolar.com", "Check availability through authorised channels."),
 ("Luminous Solar", "Inverters, batteries & solar solutions", "https://www.luminousindia.com", "Useful for hybrid/off-grid equipment comparisons."),
]

FEDERAL = ("PM Surya Ghar: Muft Bijli Yojana", "Residential rooftop CFA: ₹30,000/kW for first 2 kW; ₹18,000/kW for additional capacity up to 3 kW; maximum ₹78,000 for systems above 3 kW.", "Residential consumers with a grid-connected rooftop system; apply through the National Portal and use the applicable DISCOM/vendor process. Verify current rules before ordering.", "National Portal / your DISCOM")
PORTAL = "https://pmsuryaghar.gov.in/"
DISCOM = "https://api.solarrooftop.gov.in/grid_others/discomPortalLink"
SUBSIDIES = [(state, FEDERAL[0], FEDERAL[1], FEDERAL[2], app, source, "2026-08-22") for state, app, source in [
 ("All India — central baseline", FEDERAL[3], PORTAL),
 ("Andhra Pradesh", "Apply through the relevant DISCOM / National Portal.", DISCOM),
 ("Delhi (NCT)", "Check BSES/TPDDL process and National Portal.", DISCOM),
 ("Gujarat", "Use the applicable DISCOM/Suryagujarat route; check current state support separately.", DISCOM),
 ("Haryana", "Apply through DHBVN/UHBVN route and National Portal.", DISCOM),
 ("Karnataka", "Apply through your ESCOM and National Portal.", DISCOM),
 ("Kerala", "Apply through KSEB/Soura process and National Portal.", DISCOM),
 ("Maharashtra", "Apply through your DISCOM and National Portal.", DISCOM),
 ("Rajasthan", "Apply through the relevant DISCOM and National Portal.", DISCOM),
 ("Tamil Nadu", "Apply through TANGEDCO/DISCOM and National Portal.", DISCOM),
 ("Telangana", "Apply through the relevant DISCOM and National Portal.", DISCOM),
 ("Uttar Pradesh", "Apply through the relevant DISCOM and National Portal.", DISCOM),
]]
