import json


class RecipeMatcher:

    def __init__(self, recipe_path):
        self.recipes = self.load_recipes(recipe_path)

    def load_recipes(self, recipe_path):
        """
        Đọc recipes.json
        """
        with open(recipe_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def calculate_score(self, recipe, detected):

        detected = set(detected)

        required = set(recipe["required_ingredients"])
        optional = set(recipe["optional_ingredients"])

        # ==========================
        # Required Ingredients
        # ==========================

        matched_required = required & detected
        missing_required = required - detected

        required_score = len(matched_required) / len(required)

        if required_score < 0.5:
            return None

        # ==========================
        # Optional Ingredients
        # ==========================

        if len(optional) == 0:
            optional_score = 1

        else:

            matched_optional = optional & detected

            optional_score = len(matched_optional) / len(optional)

        # ==========================
        # Final Score
        # ==========================

        final_score = required_score * 0.8 + optional_score * 0.2

        return {

            "id": recipe["id"],

            "name": recipe["name"],

            "score": round(final_score * 100, 2),

            "cook_time": recipe["cook_time"],

            "difficulty": recipe["difficulty"],

            "matched": sorted(list(matched_required)),

            "missing": sorted(list(missing_required))

        }

    def recommend(self,
                  detected,
                  top_k=5):

        recommendations = []

        for recipe in self.recipes:

            result = self.calculate_score(
                recipe,
                detected
            )

            if result is not None:

                recommendations.append(result)

        recommendations.sort(
            key=lambda x: x["score"],
            reverse=True
        )

        return recommendations[:top_k]


if __name__ == "__main__":

    matcher = RecipeMatcher(
        "recipes/recipes.json"
    )

    detected = [

        "beef",

        "onion",

        "garlic"

    ]

    recommendations = matcher.recommend(
        detected
    )

    print("=" * 60)
    print("Detected Ingredients")
    print(", ".join(detected))
    print("=" * 60)

    if len(recommendations) == 0:

        print("Không tìm thấy món ăn phù hợp.")

    else:

        for index, recipe in enumerate(recommendations, start=1):

            print()

            print(f"{index}. {recipe['name']}")

            print(f"Score       : {recipe['score']} %")

            print(f"Cook Time   : {recipe['cook_time']}")

            print(f"Difficulty  : {recipe['difficulty']}")

            print("Matched     :", ", ".join(recipe["matched"]))

            if len(recipe["missing"]) == 0:

                print("Missing     : None")

            else:

                print("Missing     :", ", ".join(recipe["missing"]))