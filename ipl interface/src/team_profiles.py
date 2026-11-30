"""
team_profiles.py -- Enhanced IPL Team Branding, Authentic Colors, and Official Jersey Numbers
=============================================================================================
Contains refined, vibrant franchise color palettes, real player rosters with official
jersey numbers (Dhoni #7, Rohit #45, Kohli #18, etc.), and enhanced 3D vector jerseys.
"""

import textwrap

TEAM_PROFILES = {
    "Chennai Super Kings": {
        "short_name": "CSK",
        "primary_color": "#FFC700",       # Authentic Vibrant Canary Gold
        "secondary_color": "#003B7A",     # Deep Lion Royal Navy
        "accent_color": "#FFA000",        # Warm Lion Gold
        "text_color": "#0A0F1D",
        "jersey_gradient": "linear-gradient(135deg, #FFE066 0%, #FFC700 50%, #E69500 100%)",
        "duel_glow": "rgba(255, 199, 0, 0.55)",
        "badge": "🦁",
        "motto": "Whistle Podu",
        "titles": 5,
        "title_years": "2010, 2011, 2018, 2021, 2023",
        "home_ground": "MA Chidambaram Stadium, Chepauk, Chennai",
        "city": "Chennai",
        "default_player": "MS Dhoni",
        "default_number": "7",
        "players": [
            {"name": "MS Dhoni", "number": "7", "role": "Iconic Finisher / Legend"},
            {"name": "Ruturaj Gaikwad", "number": "31", "role": "Captain & Opener"},
            {"name": "Ravindra Jadeja", "number": "8", "role": "Star All-Rounder"},
            {"name": "Shivam Dube", "number": "25", "role": "Power Hitter"}
        ],
        "jersey_style": {
            "base": "#FFC700",
            "collar": "#003B7A",
            "stripes": "#003B7A",
            "accent": "#003B7A",
            "number_color": "#003B7A",
            "pattern": "camo"
        }
    },
    "Mumbai Indians": {
        "short_name": "MI",
        "primary_color": "#004BA0",       # Electric Cobalt Royal Blue
        "secondary_color": "#E5B83B",     # Shimmering Championship Gold
        "accent_color": "#00D2FF",        # Neon Lightning Blue
        "text_color": "#FFFFFF",
        "jersey_gradient": "linear-gradient(135deg, #005DC8 0%, #004BA0 50%, #002D62 100%)",
        "duel_glow": "rgba(0, 180, 255, 0.55)",
        "badge": "🌀",
        "motto": "Duniya Hila Denge",
        "titles": 5,
        "title_years": "2013, 2015, 2017, 2019, 2020",
        "home_ground": "Wankhede Stadium, Mumbai",
        "city": "Mumbai",
        "default_player": "Rohit Sharma",
        "default_number": "45",
        "players": [
            {"name": "Rohit Sharma", "number": "45", "role": "Hitman & 5-Time Champ"},
            {"name": "Hardik Pandya", "number": "33", "role": "Captain & All-Rounder"},
            {"name": "Suryakumar Yadav", "number": "63", "role": "Mr. 360 T20 Dynamo"},
            {"name": "Jasprit Bumrah", "number": "93", "role": "Apex Pace Bowler"}
        ],
        "jersey_style": {
            "base": "#004BA0",
            "collar": "#E5B83B",
            "stripes": "#E5B83B",
            "accent": "#00D2FF",
            "number_color": "#E5B83B",
            "pattern": "lightning"
        }
    },
    "Royal Challengers Bengaluru": {
        "short_name": "RCB",
        "primary_color": "#E31B23",       # High-Octane Fire Crimson
        "secondary_color": "#0C162C",     # Midnight Dark Royal Navy
        "accent_color": "#D4AF37",        # Royal Lion Gold
        "text_color": "#FFFFFF",
        "jersey_gradient": "linear-gradient(135deg, #FF2E36 0%, #E31B23 45%, #0C162C 100%)",
        "duel_glow": "rgba(227, 27, 35, 0.55)",
        "badge": "👑",
        "motto": "Ee Sala Cup Namde",
        "titles": 0,
        "title_years": "Runners-up: 2009, 2011, 2016",
        "home_ground": "M Chinnaswamy Stadium, Bengaluru",
        "city": "Bengaluru",
        "default_player": "Virat Kohli",
        "default_number": "18",
        "players": [
            {"name": "Virat Kohli", "number": "18", "role": "King Kohli / Run Machine"},
            {"name": "Faf du Plessis", "number": "13", "role": "Captain & Explosive Opener"},
            {"name": "Glenn Maxwell", "number": "32", "role": "Big Show All-Rounder"},
            {"name": "Mohammed Siraj", "number": "73", "role": "Miyan Magic Pacer"}
        ],
        "jersey_style": {
            "base": "#E31B23",
            "collar": "#0C162C",
            "stripes": "#D4AF37",
            "accent": "#0C162C",
            "number_color": "#D4AF37",
            "pattern": "split"
        }
    },
    "Kolkata Knight Riders": {
        "short_name": "KKR",
        "primary_color": "#3B1464",       # Knight Royal Velvet Purple
        "secondary_color": "#F5BA13",     # Armour Gold
        "accent_color": "#9B51E0",        # Violet Glow
        "text_color": "#FFFFFF",
        "jersey_gradient": "linear-gradient(135deg, #511E87 0%, #3B1464 50%, #1A0730 100%)",
        "duel_glow": "rgba(155, 81, 224, 0.55)",
        "badge": "⚔️",
        "motto": "Korbo Lorbo Jeetbo",
        "titles": 3,
        "title_years": "2012, 2014, 2024",
        "home_ground": "Eden Gardens, Kolkata",
        "city": "Kolkata",
        "default_player": "Shreyas Iyer",
        "default_number": "96",
        "players": [
            {"name": "Shreyas Iyer", "number": "96", "role": "Title Winning Captain"},
            {"name": "Andre Russell", "number": "12", "role": "Dre Russ Power Dynamo"},
            {"name": "Rinku Singh", "number": "35", "role": "Finisher Supreme"},
            {"name": "Sunil Narine", "number": "74", "role": "MVP All-Rounder"}
        ],
        "jersey_style": {
            "base": "#3B1464",
            "collar": "#F5BA13",
            "stripes": "#F5BA13",
            "accent": "#9B51E0",
            "number_color": "#F5BA13",
            "pattern": "knight"
        }
    },
    "Rajasthan Royals": {
        "short_name": "RR",
        "primary_color": "#FF007F",       # Vibrant Jaipur Royal Pink
        "secondary_color": "#003399",     # Rajputana Regal Cobalt Blue
        "accent_color": "#FFD700",        # Palace Gold
        "text_color": "#FFFFFF",
        "jersey_gradient": "linear-gradient(135deg, #FF2E93 0%, #FF007F 50%, #003399 100%)",
        "duel_glow": "rgba(255, 0, 127, 0.55)",
        "badge": "🛡️",
        "motto": "Halla Bol",
        "titles": 1,
        "title_years": "Inaugural Champions 2008",
        "home_ground": "Sawai Mansingh Stadium, Jaipur",
        "city": "Jaipur",
        "default_player": "Sanju Samson",
        "default_number": "11",
        "players": [
            {"name": "Sanju Samson", "number": "11", "role": "Captain & Keeper"},
            {"name": "Yashasvi Jaiswal", "number": "19", "role": "Blistering Opener"},
            {"name": "Jos Buttler", "number": "63", "role": "Jos the Boss Batter"},
            {"name": "Yuzvendra Chahal", "number": "3", "role": "All-Time IPL Wicket Taker"}
        ],
        "jersey_style": {
            "base": "#FF007F",
            "collar": "#003399",
            "stripes": "#003399",
            "accent": "#FFD700",
            "number_color": "#FFFFFF",
            "pattern": "jaipur"
        }
    },
    "Sunrisers Hyderabad": {
        "short_name": "SRH",
        "primary_color": "#FF5500",       # Blazing Solar Orange
        "secondary_color": "#121212",     # Obsidian Carbon Black
        "accent_color": "#FFAA00",        # Solar Flare Gold
        "text_color": "#FFFFFF",
        "jersey_gradient": "linear-gradient(135deg, #FF7700 0%, #FF5500 50%, #1A1A1A 100%)",
        "duel_glow": "rgba(255, 85, 0, 0.6)",
        "badge": "🦅",
        "motto": "Orange Army",
        "titles": 1,
        "title_years": "2016",
        "home_ground": "Rajiv Gandhi International Stadium, Uppal, Hyderabad",
        "city": "Hyderabad",
        "default_player": "Pat Cummins",
        "default_number": "30",
        "players": [
            {"name": "Pat Cummins", "number": "30", "role": "Captain & Pace Ace"},
            {"name": "Travis Head", "number": "62", "role": "Firestorm Opener"},
            {"name": "Heinrich Klaasen", "number": "45", "role": "Monster Finisher"},
            {"name": "Abhishek Sharma", "number": "4", "role": "Explosive Six-Hitter"}
        ],
        "jersey_style": {
            "base": "#FF5500",
            "collar": "#121212",
            "stripes": "#121212",
            "accent": "#FFAA00",
            "number_color": "#121212",
            "pattern": "fire"
        }
    },
    "Delhi Capitals": {
        "short_name": "DC",
        "primary_color": "#004B87",       # Capital Vibrant Electric Blue
        "secondary_color": "#E41A22",     # Roaring Tiger Scarlet
        "accent_color": "#00C2FF",        # Cyan Shimmer
        "text_color": "#FFFFFF",
        "jersey_gradient": "linear-gradient(135deg, #005EB8 0%, #004B87 50%, #E41A22 100%)",
        "duel_glow": "rgba(0, 150, 255, 0.55)",
        "badge": "🐯",
        "motto": "Roar Macha",
        "titles": 0,
        "title_years": "Runners-up: 2020",
        "home_ground": "Arun Jaitley Stadium, Delhi",
        "city": "Delhi",
        "default_player": "Rishabh Pant",
        "default_number": "17",
        "players": [
            {"name": "Rishabh Pant", "number": "17", "role": "Captain & Maverick Batter"},
            {"name": "Axar Patel", "number": "20", "role": "Vice Captain All-Rounder"},
            {"name": "Kuldeep Yadav", "number": "23", "role": "Mystery Spin Wizard"},
            {"name": "David Warner", "number": "31", "role": "IPL Legend Opener"}
        ],
        "jersey_style": {
            "base": "#004B87",
            "collar": "#E41A22",
            "stripes": "#E41A22",
            "accent": "#00C2FF",
            "number_color": "#FFFFFF",
            "pattern": "tiger"
        }
    },
    "Punjab Kings": {
        "short_name": "PBKS",
        "primary_color": "#ED1B24",       # Intense Passion Crimson Red
        "secondary_color": "#D4AF37",     # Prestige Gold
        "accent_color": "#FFFFFF",        # Pure White
        "text_color": "#FFFFFF",
        "jersey_gradient": "linear-gradient(135deg, #FF2B34 0%, #ED1B24 50%, #990008 100%)",
        "duel_glow": "rgba(237, 27, 36, 0.55)",
        "badge": "🦁",
        "motto": "Sadda Punjab",
        "titles": 0,
        "title_years": "Runners-up: 2014",
        "home_ground": "PCA Stadium, Mohali / Mullanpur",
        "city": "Mohali / Chandigarh",
        "default_player": "Sam Curran",
        "default_number": "58",
        "players": [
            {"name": "Sam Curran", "number": "58", "role": "Captain & All-Rounder"},
            {"name": "Shikhar Dhawan", "number": "42", "role": "Gabbar Legend Opener"},
            {"name": "Arshdeep Singh", "number": "2", "role": "Death Overs Yorker King"},
            {"name": "Shashank Singh", "number": "27", "role": "Clutch Finisher"}
        ],
        "jersey_style": {
            "base": "#ED1B24",
            "collar": "#D4AF37",
            "stripes": "#D4AF37",
            "accent": "#FFFFFF",
            "number_color": "#D4AF37",
            "pattern": "goldstripe"
        }
    },
    "Gujarat Titans": {
        "short_name": "GT",
        "primary_color": "#0E1726",       # Deep Titan Stealth Navy
        "secondary_color": "#C29F42",     # Champagne Titan Gold
        "accent_color": "#00F2FE",        # Neon Electric Cyan
        "text_color": "#FFFFFF",
        "jersey_gradient": "linear-gradient(135deg, #1C2738 0%, #0E1726 50%, #060B12 100%)",
        "duel_glow": "rgba(0, 242, 254, 0.5)",
        "badge": "⚡",
        "motto": "Aava De",
        "titles": 1,
        "title_years": "Debut Champions 2022",
        "home_ground": "Narendra Modi Stadium, Ahmedabad",
        "city": "Ahmedabad",
        "default_player": "Shubman Gill",
        "default_number": "77",
        "players": [
            {"name": "Shubman Gill", "number": "77", "role": "Captain & Orange Cap King"},
            {"name": "Rashid Khan", "number": "19", "role": "Vice Captain & Wizard"},
            {"name": "David Miller", "number": "10", "role": "Killer Miller Finisher"},
            {"name": "Sai Sudharsan", "number": "23", "role": "Anchor Top-Order Star"}
        ],
        "jersey_style": {
            "base": "#0E1726",
            "collar": "#C29F42",
            "stripes": "#00F2FE",
            "accent": "#C29F42",
            "number_color": "#C29F42",
            "pattern": "tech"
        }
    },
    "Lucknow Super Giants": {
        "short_name": "LSG",
        "primary_color": "#00A3E0",       # Vibrant Adab Sky Cyan
        "secondary_color": "#FF6E14",     # Saffron Sunrise Orange
        "accent_color": "#11235A",        # Midnight Royal Navy
        "text_color": "#FFFFFF",
        "jersey_gradient": "linear-gradient(135deg, #00B4D8 0%, #00A3E0 50%, #11235A 100%)",
        "duel_glow": "rgba(0, 163, 224, 0.55)",
        "badge": "🦅",
        "motto": "Ab Apni Baari Hai",
        "titles": 0,
        "title_years": "Playoffs: 2022, 2023",
        "home_ground": "BRSABV Ekana Cricket Stadium, Lucknow",
        "city": "Lucknow",
        "default_player": "KL Rahul",
        "default_number": "1",
        "players": [
            {"name": "KL Rahul", "number": "1", "role": "Captain & Master Anchor"},
            {"name": "Nicholas Pooran", "number": "29", "role": "Vice Captain Six Machine"},
            {"name": "Marcus Stoinis", "number": "17", "role": "Big-Hitting Powerhouse"},
            {"name": "Mayank Yadav", "number": "71", "role": "156+ KMPH Thunder Pacer"}
        ],
        "jersey_style": {
            "base": "#00A3E0",
            "collar": "#FF6E14",
            "stripes": "#FF6E14",
            "accent": "#11235A",
            "number_color": "#FFFFFF",
            "pattern": "wings"
        }
    },
    # Legacy franchises
    "Deccan Chargers": {
        "short_name": "DC-L",
        "primary_color": "#2E3A59",
        "secondary_color": "#C0C0C0",
        "accent_color": "#D4AF37",
        "text_color": "#FFFFFF",
        "jersey_gradient": "linear-gradient(135deg, #3A4A72 0%, #2E3A59 50%, #1A2133 100%)",
        "duel_glow": "rgba(46, 58, 89, 0.45)",
        "badge": "🐂",
        "motto": "Play With Fire",
        "titles": 1,
        "title_years": "Champions 2009",
        "home_ground": "Rajiv Gandhi International Stadium, Hyderabad",
        "city": "Hyderabad",
        "default_player": "Adam Gilchrist",
        "default_number": "18",
        "players": [
            {"name": "Adam Gilchrist", "number": "18", "role": "Winning Captain"},
            {"name": "Rohit Sharma", "number": "45", "role": "Emerging Star"}
        ],
        "jersey_style": {
            "base": "#2E3A59",
            "collar": "#C0C0C0",
            "stripes": "#C0C0C0",
            "accent": "#FFFFFF",
            "number_color": "#C0C0C0"
        }
    },
    "Rising Pune Supergiant": {
        "short_name": "RPS",
        "primary_color": "#4A154B",
        "secondary_color": "#E91E63",
        "accent_color": "#F39C12",
        "text_color": "#FFFFFF",
        "jersey_gradient": "linear-gradient(135deg, #5B1A5C 0%, #4A154B 50%, #E91E63 100%)",
        "duel_glow": "rgba(74, 21, 75, 0.45)",
        "badge": "🌟",
        "motto": "Dum Laga Ke",
        "titles": 0,
        "title_years": "Finalist 2017",
        "home_ground": "MCA Stadium, Pune",
        "city": "Pune",
        "default_player": "Steve Smith",
        "default_number": "49",
        "players": [
            {"name": "Steve Smith", "number": "49", "role": "Captain"},
            {"name": "MS Dhoni", "number": "7", "role": "Finisher"}
        ],
        "jersey_style": {
            "base": "#4A154B",
            "collar": "#E91E63",
            "stripes": "#F39C12",
            "accent": "#FFFFFF",
            "number_color": "#F39C12"
        }
    },
    "Gujarat Lions": {
        "short_name": "GL",
        "primary_color": "#E65A1E",
        "secondary_color": "#2A52BE",
        "accent_color": "#FFC107",
        "text_color": "#FFFFFF",
        "jersey_gradient": "linear-gradient(135deg, #F06A30 0%, #E65A1E 50%, #2A52BE 100%)",
        "duel_glow": "rgba(230, 90, 30, 0.45)",
        "badge": "🦁",
        "motto": "Game Maari Chhe",
        "titles": 0,
        "title_years": "Table Topper 2016",
        "home_ground": "SCA Stadium, Rajkot",
        "city": "Rajkot",
        "default_player": "Suresh Raina",
        "default_number": "3",
        "players": [
            {"name": "Suresh Raina", "number": "3", "role": "Captain / Mr IPL"}
        ],
        "jersey_style": {
            "base": "#E65A1E",
            "collar": "#2A52BE",
            "stripes": "#2A52BE",
            "accent": "#FFC107",
            "number_color": "#FFFFFF"
        }
    },
    "Pune Warriors": {
        "short_name": "PWI",
        "primary_color": "#2F3E46",
        "secondary_color": "#357ABD",
        "accent_color": "#52B788",
        "text_color": "#FFFFFF",
        "jersey_gradient": "linear-gradient(135deg, #354F52 0%, #2F3E46 50%, #357ABD 100%)",
        "duel_glow": "rgba(47, 62, 70, 0.45)",
        "badge": "⚔️",
        "motto": "Warriors of Pune",
        "titles": 0,
        "title_years": "2011-2013",
        "home_ground": "Subrata Roy Sahara Stadium, Pune",
        "city": "Pune",
        "default_player": "Yuvraj Singh",
        "default_number": "12",
        "players": [
            {"name": "Yuvraj Singh", "number": "12", "role": "Iconic Power Hitter"}
        ],
        "jersey_style": {
            "base": "#2F3E46",
            "collar": "#357ABD",
            "stripes": "#52B788",
            "accent": "#FFFFFF",
            "number_color": "#FFFFFF"
        }
    },
    "Kochi Tuskers Kerala": {
        "short_name": "KTK",
        "primary_color": "#5E2750",
        "secondary_color": "#F58220",
        "accent_color": "#FFD700",
        "text_color": "#FFFFFF",
        "jersey_gradient": "linear-gradient(135deg, #743063 0%, #5E2750 50%, #F58220 100%)",
        "duel_glow": "rgba(94, 39, 80, 0.45)",
        "badge": "🐘",
        "motto": "Tuskers Roar",
        "titles": 0,
        "title_years": "2011",
        "home_ground": "Nehru Stadium, Kochi",
        "city": "Kochi",
        "default_player": "Mahela Jayawardene",
        "default_number": "27",
        "players": [
            {"name": "Mahela Jayawardene", "number": "27", "role": "Captain"}
        ],
        "jersey_style": {
            "base": "#5E2750",
            "collar": "#F58220",
            "stripes": "#FFD700",
            "accent": "#FFFFFF",
            "number_color": "#FFFFFF"
        }
    }
}

# Rebranded and Classic Franchise Aliases (Ensures both Bangalore/Bengaluru, Delhi Daredevils/Capitals, Kings XI Punjab/Punjab Kings are valid)
TEAM_PROFILES["Royal Challengers Bangalore"] = {
    **TEAM_PROFILES["Royal Challengers Bengaluru"],
    "short_name": "RCB",
}
TEAM_PROFILES["Kings XI Punjab"] = {
    **TEAM_PROFILES["Punjab Kings"],
    "short_name": "KXIP",
    "motto": "Live Punjabi, Play Punjabi",
}
TEAM_PROFILES["Delhi Daredevils"] = {
    **TEAM_PROFILES["Delhi Capitals"],
    "short_name": "DD",
    "motto": "Dhadkega Dil Gunjega Dilli",
}
TEAM_PROFILES["Rising Pune Supergiants"] = {
    **TEAM_PROFILES["Rising Pune Supergiant"],
    "short_name": "RPS",
}
TEAM_PROFILES["Pune Warriors India"] = {
    **TEAM_PROFILES["Pune Warriors"],
    "short_name": "PWI",
}

TEAM_NAME_STANDARDIZATION = {
    "Royal Challengers Bangalore": "Royal Challengers Bengaluru",
    "Royal Challengers Bengaluru": "Royal Challengers Bengaluru",
    "Delhi Daredevils": "Delhi Capitals",
    "Delhi Capitals": "Delhi Capitals",
    "Kings XI Punjab": "Punjab Kings",
    "Punjab Kings": "Punjab Kings",
    "Rising Pune Supergiants": "Rising Pune Supergiant",
    "Rising Pune Supergiant": "Rising Pune Supergiant",
    "Pune Warriors India": "Pune Warriors",
    "Pune Warriors": "Pune Warriors",
    "Deccan Chargers": "Deccan Chargers",
    "Chennai Super Kings": "Chennai Super Kings",
    "Mumbai Indians": "Mumbai Indians",
    "Kolkata Knight Riders": "Kolkata Knight Riders",
    "Rajasthan Royals": "Rajasthan Royals",
    "Sunrisers Hyderabad": "Sunrisers Hyderabad",
    "Gujarat Titans": "Gujarat Titans",
    "Lucknow Super Giants": "Lucknow Super Giants",
    "Gujarat Lions": "Gujarat Lions",
    "Kochi Tuskers Kerala": "Kochi Tuskers Kerala",
}

ACTIVE_TEAMS = [
    "Chennai Super Kings",
    "Mumbai Indians",
    "Royal Challengers Bangalore",
    "Kolkata Knight Riders",
    "Rajasthan Royals",
    "Sunrisers Hyderabad",
    "Delhi Capitals",
    "Punjab Kings",
    "Gujarat Titans",
    "Lucknow Super Giants",
    "Royal Challengers Bengaluru",
    "Kings XI Punjab",
    "Delhi Daredevils"
]

def get_team_profile(team_name):
    if team_name in TEAM_PROFILES:
        prof = dict(TEAM_PROFILES[team_name])
    else:
        norm = TEAM_NAME_STANDARDIZATION.get(team_name, team_name)
        prof = dict(TEAM_PROFILES[norm]) if norm in TEAM_PROFILES else None

    if prof:
        if prof.get("captain") is None:
            cap = None
            for p in prof.get("players", []):
                if "captain" in p.get("role", "").lower():
                    cap = p["name"]
                    break
            prof["captain"] = cap or prof.get("default_player", "Captain")
        return prof
    return {
        "short_name": team_name[:3].upper(),
        "primary_color": "#4A5568",
        "secondary_color": "#A0AEC0",
        "accent_color": "#E2E8F0",
        "text_color": "#FFFFFF",
        "jersey_gradient": "linear-gradient(135deg, #4A5568 0%, #2D3748 100%)",
        "duel_glow": "rgba(74, 85, 104, 0.45)",
        "badge": "🏏",
        "motto": "IPL Contender",
        "titles": 0,
        "title_years": "-",
        "home_ground": "Neutral Ground",
        "city": "India",
        "default_player": "Star Player",
        "default_number": "10",
        "players": [
            {"name": "Star Player", "number": "10", "role": "Key Batter"}
        ],
        "jersey_style": {
            "base": "#4A5568",
            "collar": "#A0AEC0",
            "stripes": "#CBD5E0",
            "accent": "#FFFFFF",
            "number_color": "#FFFFFF",
            "pattern": "plain"
        }
    }

def generate_jersey_svg(team_name, number=None, player_name=None):
    """
    Renders an authentic vector 3D sports jersey with franchise patterns,
    crisp aero contouring, and authentic jersey number.
    """
    profile = get_team_profile(team_name)
    style = profile.get("jersey_style", {})
    short = profile["short_name"]
    base = style.get("base", profile["primary_color"])
    collar = style.get("collar", profile["secondary_color"])
    stripes = style.get("stripes", profile["secondary_color"])
    accent = style.get("accent", "#FFFFFF")
    num_col = style.get("number_color", "#FFFFFF")
    
    num_str = str(number) if number is not None else profile.get("default_number", "07")
    p_name = player_name if player_name else profile.get("default_player", short)

    # Specific franchise patterns
    pattern_overlay = ""
    if short == "CSK":
        # Military Camouflage Shoulder bands
        pattern_overlay = f"""
        <path d="M 65,48 L 95,58 L 78,85 L 30,70 Z" fill="{collar}" opacity="0.35" />
        <path d="M 175,48 L 145,58 L 162,85 L 210,70 Z" fill="{collar}" opacity="0.35" />
        <path d="M 105,170 Q 120,185 135,170" stroke="{collar}" stroke-width="3" fill="none" opacity="0.4" />
        """
    elif short == "MI":
        # Gold razor lightning shards
        pattern_overlay = f"""
        <polygon points="120,80 135,120 125,120 138,150 115,115 125,115" fill="{stripes}" opacity="0.25" />
        <line x1="80" y1="60" x2="160" y2="60" stroke="{stripes}" stroke-width="2" opacity="0.8" />
        """
    elif short == "RCB":
        # Angled dark navy upper chest block
        pattern_overlay = f"""
        <path d="M 65,48 L 175,48 L 165,110 L 75,110 Z" fill="{collar}" opacity="0.95" />
        <line x1="75" y1="110" x2="165" y2="110" stroke="{accent}" stroke-width="2.5" />
        """
    elif short == "SRH":
        # Blazing chevron flame stripes
        pattern_overlay = f"""
        <path d="M 90,130 L 120,150 L 150,130" stroke="{stripes}" stroke-width="4" fill="none" opacity="0.7" />
        <path d="M 85,150 L 120,170 L 155,150" stroke="{stripes}" stroke-width="4" fill="none" opacity="0.7" />
        """

    svg = f"""
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 280" width="100%" height="100%" style="filter: drop-shadow(0 14px 28px {profile['duel_glow']});">
      <defs>
        <linearGradient id="bodyGrad_{short}" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="{base}" />
          <stop offset="60%" stop-color="{base}" />
          <stop offset="100%" stop-color="{collar}" />
        </linearGradient>
        <linearGradient id="sleeveL_{short}" x1="100%" y1="0%" x2="0%" y2="100%">
          <stop offset="0%" stop-color="{collar}" />
          <stop offset="100%" stop-color="{base}" />
        </linearGradient>
        <linearGradient id="sleeveR_{short}" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="{collar}" />
          <stop offset="100%" stop-color="{base}" />
        </linearGradient>
        <filter id="athleticGlow_{short}" x="-15%" y="-15%" width="130%" height="130%">
          <feDropShadow dx="0" dy="5" stdDeviation="6" flood-color="rgba(0,0,0,0.6)" />
        </filter>
      </defs>

      <!-- Left Sleeve -->
      <polygon points="65,48 10,95 38,135 75,100" fill="url(#sleeveL_{short})" stroke="{stripes}" stroke-width="1.8" />
      <line x1="15" y1="92" x2="35" y2="130" stroke="{stripes}" stroke-width="4" stroke-linecap="round" />

      <!-- Right Sleeve -->
      <polygon points="175,48 230,95 202,135 165,100" fill="url(#sleeveR_{short})" stroke="{stripes}" stroke-width="1.8" />
      <line x1="225" y1="92" x2="205" y2="130" stroke="{stripes}" stroke-width="4" stroke-linecap="round" />

      <!-- Main Torso -->
      <path d="M 65,48 L 95,58 Q 120,70 145,58 L 175,48 L 168,245 Q 120,254 72,245 Z" 
            fill="url(#bodyGrad_{short})" 
            stroke="{collar}" stroke-width="2.2" 
            filter="url(#athleticGlow_{short})" />

      {pattern_overlay}

      <!-- Aero Side Mesh Contours -->
      <path d="M 75,105 Q 86,170 76,244" stroke="{stripes}" stroke-width="4.5" fill="none" opacity="0.85" />
      <path d="M 165,105 Q 154,170 164,244" stroke="{stripes}" stroke-width="4.5" fill="none" opacity="0.85" />

      <!-- Athletic V-Collar -->
      <polygon points="95,58 120,102 145,58 135,48 120,72 105,48" fill="{collar}" stroke="{accent}" stroke-width="1.8" />

      <!-- Franchise Badge Crest -->
      <circle cx="95" cy="116" r="16" fill="{collar}" stroke="{accent}" stroke-width="1.8" opacity="0.95" />
      <text x="95" y="121" text-anchor="middle" font-size="14" fill="{accent}">{profile['badge']}</text>

      <!-- Official IPL Logo Badge -->
      <rect x="133" y="109" width="24" height="14" rx="3" fill="rgba(255,255,255,0.25)" stroke="{accent}" stroke-width="1" />
      <text x="145" y="120" text-anchor="middle" font-family="'Outfit', sans-serif" font-weight="900" font-size="8" fill="#FFFFFF">IPL</text>

      <!-- Franchise Short Code Across Chest -->
      <text x="120" y="152" text-anchor="middle" font-family="'Outfit', sans-serif" font-weight="900" font-size="17" fill="{accent}" letter-spacing="1">
        {short}
      </text>

      <!-- OFFICIAL CURRENT JERSEY NUMBER -->
      <text x="120" y="206" text-anchor="middle" font-family="'Outfit', sans-serif" font-weight="900" font-size="42" fill="{num_col}" opacity="0.98" stroke="{accent}" stroke-width="1">
        {num_str}
      </text>

      <!-- Player Name Lower Banner -->
      <rect x="70" y="222" width="100" height="16" rx="4" fill="rgba(10,15,29,0.7)" stroke="rgba(255,255,255,0.15)" stroke-width="1" />
      <text x="120" y="234" text-anchor="middle" font-family="'Plus Jakarta Sans', sans-serif" font-weight="800" font-size="9.5" fill="#FFFFFF" letter-spacing="1.2">
        {p_name.upper()}
      </text>
    </svg>
    """
    return textwrap.dedent(svg).strip()
