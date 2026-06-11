# AI Travel Destination Recommendation Agent

places = [
    {
        "name": "Coorg",
        "best_months": ["Oct", "Nov", "Dec"],
        "places_to_visit": ["Abbey Falls", "Raja Seat", "Dubare Elephant Camp"],
        "hotels": ["Coorg Resort", "Hill View Stay"]
    },
    {
        "name": "Ooty",
        "best_months": ["Apr", "May"],
        "places_to_visit": ["Botanical Garden", "Ooty Lake", "Doddabetta Peak"],
        "hotels": ["Lake View Hotel", "Ooty Residency"]
    },
    {
        "name": "Munnar",
        "best_months": ["Sep", "Oct", "Nov"],
        "places_to_visit": ["Tea Gardens", "Eravikulam National Park"],
        "hotels": ["Green Valley Resort", "Munnar Stay"]
    },
    {
        "name": "Mysore",
        "best_months": ["Oct", "Nov"],
        "places_to_visit": ["Mysore Palace", "Chamundi Hills"],
        "hotels": ["Royal Inn", "City Comfort"]
    },
    {
        "name": "Pondicherry",
        "best_months": ["Nov", "Dec", "Jan"],
        "places_to_visit": ["Rock Beach", "Auroville"],
        "hotels": ["Sea Breeze Hotel", "Beach Stay"]
    }
]

print("===== AI Travel Destination Agent =====")

month = input("Enter Month (e.g. Nov): ").capitalize()[:3]

available_places = []

for place in places:
    if month in place["best_months"]:
        available_places.append(place)

if len(available_places) == 0:
    print("\nNo destinations available for this month.")
else:
    print("\nRecommended Destinations:")

    for i in range(len(available_places)):
        print(f"{i+1}. {available_places[i]['name']}")

    choice = int(input("\nSelect Destination Number: "))

    if choice < 1 or choice > len(available_places):
        print("Invalid Selection")
    else:
        selected = available_places[choice - 1]

        print("\nDestination:", selected["name"])

        print("\nPlaces to Visit:")
        for p in selected["places_to_visit"]:
            print("-", p)

        print("\nRecommended Hotels:")
        for h in selected["hotels"]:
            print("-", h)

print("\nThank You For Using AI Travel Destination Agent")