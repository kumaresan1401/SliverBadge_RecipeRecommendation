import streamlit as st
import pandas as pd

# Load dataset
df = pd.read_csv("recipe.csv")

# Page settings
st.set_page_config(
    page_title="Recipe Recommendation Engine",
    layout="centered"
)

# Title
st.title("🍳 AI Recipe Recommendation Engine")

st.write("Get recipe suggestions based on your ingredients!")

# User Inputs
ingredients_input = st.text_input(
    "Enter Ingredients (comma separated)"
)

diet = st.selectbox(
    "Select Diet Type",
    ["Any", "Vegetarian", "Non-Vegetarian"]
)

skill = st.selectbox(
    "Select Cooking Skill Level",
    ["Any", "Beginner", "Intermediate"]
)

# Recommendation Button
if st.button("Recommend Recipes"):

    user_ingredients = [
        item.strip().lower()
        for item in ingredients_input.split(",")
    ]

    filtered_df = df.copy()

    # Filter by diet
    if diet != "Any":
        filtered_df = filtered_df[
            filtered_df["Diet"] == diet
        ]

    # Filter by skill
    if skill != "Any":
        filtered_df = filtered_df[
            filtered_df["Skill"] == skill
        ]

    # Ingredient Matching
    matched_recipes = []

    for index, row in filtered_df.iterrows():

        recipe_ingredients = [
            item.strip().lower()
            for item in row["Ingredients"].split(",")
        ]

        match_count = len(
            set(user_ingredients).intersection(recipe_ingredients)
        )

        if match_count > 0:
            matched_recipes.append({
                "Recipe": row["Recipe"],
                "MatchCount": match_count,
                "Time": row["Time"],
                "Instructions": row["Instructions"]
            })

    # Sort by highest ingredient match
    matched_recipes = sorted(
        matched_recipes,
        key=lambda x: x["MatchCount"],
        reverse=True
    )

    # Display Results
    if matched_recipes:

        st.success("Recipes Found!")

        for recipe in matched_recipes:

            st.subheader(recipe["Recipe"])

            st.write(
                f"✅ Matching Ingredients: {recipe['MatchCount']}"
            )

            st.write(
                f"⏰ Cooking Time: {recipe['Time']} mins"
            )

            st.write(
                f"👨‍🍳 Instructions: {recipe['Instructions']}"
            )

            st.divider()

    else:
        st.error("No matching recipes found.")