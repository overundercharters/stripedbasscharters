"""Site settings and content for stripedbasscharters.com.

To make a new feeder site: copy this repo, then edit ONLY this file (plus
index.html and img/), and run:  python3 tools/build_pages.py
House rules: never show prices (link to the rates page), never name a captain.
"""
DOMAIN = "stripedbasscharters.com"
SITE = "https://" + DOMAIN
SITE_NAME = "Striped Bass Charters"
LOGO_HTML = '<img src="/img/ou-mark.svg" alt="Over Under Charters" width="44" height="44">STRIPED <span>BASS</span> CHARTERS'
NAV = [("/#run", "The fall run"), ("/#trip", "The trip"), ("/#fleet", "The boats"), ("/#bring", "What to bring"), ("/#faq", "FAQ"), ("/#book", "Book")]
SMS_BODY = "Hi%2C%20I%27m%20interested%20in%20a%20striped%20bass%20trip.%20Dates%3A%20%20Group%20size%3A%20"
OTHERS_HEADING = "More ways to fish with us"
LOCATION_SUFFIX = "from Avalon, NJ"   # used in trip schema names
DEFAULT_BOOK = "inshore"              # trip type for the mobile-bar Book button
BOATS_LINE = ("Every trip is a private charter for your group of up to 6, on OVER UNDER (54' Bertram) or "
              "LOW PROFILE (55' Custom Carolina). All captains are USCG-licensed and the charters are commercially insured.")
DEPOSIT = {"offshore": "$500", "inshore": "$150", "bahamas": "$500"}

# Shared business details (same on every Over Under site)
RATES = "https://overundercharters.com/fishing-charters/daily-rates/"
BOOK_BASE = "https://book.overundercharters.com/"
TEL = "tel:+18666828862"
TEL_SHOW = "866-682-8862"
SMS_NUMBER = "+16097809890"
SMS_SHOW = "609-780-9890"
ADDRESS = "Avalon Marine Center, 701 Old Avalon Blvd, Unit 4, Avalon, NJ 08202"
GHL_CHAT_WIDGET = "686254b581758b27dd3bfa13"
SOCIAL = [("https://www.overundercharters.com", "overundercharters.com"),
          ("https://www.facebook.com/fishOverUnder", "Facebook"),
          ("https://www.instagram.com/fishoverunder/", "Instagram")]
PRIVACY_UPDATED = "December 2, 2026"

# Trip pages. "book" = offshore | inshore | bahamas, or None (no online calendar
# for this trip yet: buttons text us instead); "short" = footer link text.
TRIPS = [
    {
        "slug": "fall-striped-bass-trip",
        "short": "Fall striped bass trip", "book": "inshore",
        "eyebrow": "The season ends December 24",
        "hrs": "5",
        "name": "Fall Striped Bass Trip",
        "title": "Fall Striped Bass Charter, South Jersey (Avalon, NJ) | Striped Bass Charters",
        "desc": "Private 5-hour striped bass charter from Avalon, NJ for up to 6, fall through December 24. Fish the migrating stripers along the Cape May County beaches and inlets.",
        "h1": "Fall <em>striped bass</em> trip",
        "lede": "Five hours on the fall striper run, a few minutes from the dock. Pick a morning or afternoon trip, any day through Christmas Eve.",
        "img": "striper-kid", "alt": "A young angler holding a striped bass on the boat",
        "facts": [("Trip length", "5 hours"), ("Departs", "7 AM or 12:30 PM"), ("Fishes", "Beaches &amp; inlets, inside 3 miles"),
                  ("Target", "Striped bass"), ("Group", "Private, up to 6"), ("Season", "Fall to Dec 24")],
        "intro": [
            "When the ocean cools in the fall, striped bass follow the bait south along the Jersey Shore and feed hard off the beaches and inlets of Cape May County. It's some of the best inshore fishing of the year, and it happens after the summer crowds have gone home.",
            "We leave from Avalon Marine Center and are fishing within minutes. Depending on the day we troll, cast or live-line bait to feeding fish, often watching for birds working over the bait. Striped bass can't be fished more than 3 miles from shore, so we stay close to the beach the whole trip.",
            "The crew rigs everything and coaches anyone who's new to it, so nobody needs experience. Every fish we keep is measured against New Jersey's current size and bag limits.",
        ],
        "timeline": [("7:00 AM or 12:30 PM", "Meet the crew at Avalon Marine Center, 15 minutes early. Dress warm."),
                     ("First few minutes", "Run out the inlet and start looking for birds, bait and marks on the sonar."),
                     ("Next 4 hours", "Troll, cast or live-line to feeding stripers along the beaches and inlets."),
                     ("Last half hour", "Head back while the crew cleans any keepers."),
                     ("12:00 or 5:30 PM", "Back at the dock with fillets and photos.")],
        "species": ["Striped bass", "Bluefish", "False albacore (early fall)"],
        "fit": [
            "Anglers who want a shot at a big striper close to home.",
            "Fall visitors and locals looking for a trip after the summer season.",
            "Families: the run is close to shore and there's no age limit.",
            "A holiday gift. The season runs right up to Christmas Eve, and gift certificates are good for 12 months.",
        ],
        "season": "Striped bass trips run in the fall through December 24. The exact timing of the run shifts a little each year with the water temperature. No trips run from December 25 to February 28.",
        "faq": [
            ("When is striped bass season?", "Our striped bass trips run through the fall until December 24. The best weeks change a little every year with the water temperature, so text us and we'll tell you how the fishing is right now."),
            ("What should I wear?", "Layers, a warm hat and gloves, and a waterproof jacket and pants. It's colder on the water than on land, especially in December."),
            ("Can we keep a striped bass?", "Yes, within New Jersey's current size and bag limits. The crew knows the rules and measures every fish."),
        ],
    },
]
