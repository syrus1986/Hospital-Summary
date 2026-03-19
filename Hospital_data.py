import pandas as pd

df=pd.read_csv("D:\pytho script\Hospital\Hospitals In India (Anonymized).csv")
# print(df)

# print(df.isnull)

# Preview the data
print(df.head())

# 1. Find top-rated hospitals in each city
top_hospitals = df.loc[df.groupby("City")["Rating"].idxmax()]
print("\nTop-rated hospitals per city:")
print(top_hospitals[["City", "State", "Rating", "Number of Reviews"]])

# 2. Average rating by state
avg_rating_state = df.groupby("State")["Rating"].mean().sort_values(ascending=False)
print("\nAverage rating by state:")
print(avg_rating_state)

# 3. Hospitals with most reviews
most_reviewed = df.sort_values("Number of Reviews", ascending=False).head(10)
print("\nHospitals with most reviews:")
print(most_reviewed[["City", "State", "Rating", "Number of Reviews"]])

# 4. Distribution of ratings
rating_distribution = df["Rating"].value_counts().sort_index()
print("\nRating distribution:")
print(rating_distribution)

with pd.ExcelWriter("Hospital_in_India_summary.xlsx",engine="xlsxwriter")as writer:
    df.to_excel(writer,sheet_name="Raw data",index=False)
    top_hospitals.to_excel(writer,sheet_name="hospitals")
    avg_rating_state.to_excel(writer,sheet_name="most state avg")
    most_reviewed.to_excel(writer,sheet_name="Most review")
    rating_distribution.to_excel(writer,sheet_name="Most rating")

print("Report exported to Hospital_in_India_summary.xlsx")

