import pandas as pd

data = pd.read_csv("careers.csv")


def recommend(skill, interest, experience):

    recommendations = []

    for _, row in data.iterrows():

        if (
            row["Skills"].strip().lower() == skill.strip().lower()
            and row["Interest"].strip().lower() == interest.strip().lower()
            and row["Experience"].strip().lower() == experience.strip().lower()
        ):

            recommendations.append(
                (
                    row["Career"],
                    row["Certification"]
                )
            )

    return recommendations