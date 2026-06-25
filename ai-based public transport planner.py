import random

class PublicTransportPlanner:

    def __init__(self):
        self.routes = [
            {
                "source": "Chennai Central",
                "destination": "Airport",
                "mode": "Metro",
                "route": "Blue Line",
                "distance": 18,
                "fare": 40,
                "time": 25
            },
            {
                "source": "Chennai Central",
                "destination": "Airport",
                "mode": "Bus",
                "route": "Bus 101",
                "distance": 15,
                "fare": 20,
                "time": 45
            },
            {
                "source": "Chennai Central",
                "destination": "Airport",
                "mode": "Train",
                "route": "Local Train",
                "distance": 20,
                "fare": 30,
                "time": 35
            },
            {
                "source": "Tambaram",
                "destination": "Airport",
                "mode": "Bus",
                "route": "Bus 515",
                "distance": 12,
                "fare": 15,
                "time": 30
            },
            {
                "source": "Tambaram",
                "destination": "Airport",
                "mode": "Metro",
                "route": "Green Line",
                "distance": 10,
                "fare": 35,
                "time": 18
            },
            {
                "source": "Guindy",
                "destination": "Airport",
                "mode": "Metro",
                "route": "Airport Express",
                "distance": 8,
                "fare": 25,
                "time": 12
            }
        ]

    def predict_delay(self):
        return random.randint(0, 9)

    def calculate_ai_score(self, route):

        delay = self.predict_delay()
        adjusted_time = route["time"] + delay

        score = (
            (100 - adjusted_time) * 0.5 +
            (100 - route["fare"]) * 0.3 +
            (100 - route["distance"]) * 0.2
        )

        return round(score, 2), delay

    def find_routes(self, source, destination):

        available_routes = []

        for route in self.routes:
            if (route["source"].lower() == source.lower()
                    and route["destination"].lower() == destination.lower()):

                score, delay = self.calculate_ai_score(route)

                route_copy = route.copy()
                route_copy["predicted_delay"] = delay
                route_copy["ai_score"] = score

                available_routes.append(route_copy)

        return available_routes

    def recommend_route(self, source, destination):

        routes = self.find_routes(source, destination)

        if len(routes) == 0:
            print("\nNo routes found!")
            return

        routes.sort(
            key=lambda x: x["ai_score"],
            reverse=True
        )

        best = routes[0]

        print("\n" + "=" * 50)
        print("AI PUBLIC TRANSPORT PLANNER")
        print("=" * 50)

        print(f"\nSource      : {source}")
        print(f"Destination : {destination}")

        print("\nBEST ROUTE RECOMMENDATION")
        print("-" * 30)

        print(f"Mode              : {best['mode']}")
        print(f"Route             : {best['route']}")
        print(f"Distance          : {best['distance']} km")
        print(f"Fare              : ₹{best['fare']}")
        print(f"Travel Time       : {best['time']} mins")
        print(f"Predicted Delay   : {best['predicted_delay']} mins")
        print(f"AI Score          : {best['ai_score']}")

        print("\nALTERNATIVE ROUTES")
        print("-" * 30)

        for row in routes:

            print(f"\nMode: {row['mode']}")
            print(f"Route: {row['route']}")
            print(f"Distance: {row['distance']} km")
            print(f"Fare: ₹{row['fare']}")
            print(f"Time: {row['time']} mins")
            print(f"Delay Prediction: {row['predicted_delay']} mins")
            print(f"AI Score: {row['ai_score']}")

        print("\nThank you for using AI Transport Planner")

planner = PublicTransportPlanner()

print("=" * 50)
print("WELCOME TO AI PUBLIC TRANSPORT PLANNER")
print("=" * 50)

print("\nAvailable Sources:")
print("1. Chennai Central")
print("2. Tambaram")
print("3. Guindy")

source = input("\nEnter Source: ")
destination = input("Enter Destination: ")

planner.recommend_route(source, destination)
