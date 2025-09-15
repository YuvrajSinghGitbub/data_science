import pandas as pd


def main() -> None:
    data = pd.DataFrame(
        {
            "name": ["name 1", "name 2", "name 3", "name 4", "name 5"],
            "height": [5.5, 6.0, 5.8, 5.3, 6.1],
            "qualification": ["B.Sc", "BBA", "MBA", "B.Sc", "BBA"],
        }
    )
    print(f"before modification:\n{data}\n")

    # -------- Adding a new row/column --------
    # data.loc[len(data.index)] = ["name 6", 5.8, "B.Tech"]
    # data["address"] = ["Delhi", "Punjab", "Mahrastra", "Haryana", "Himachal"]

    # -------- Deleting a row/column --------
    # data.drop(1, axis=0, inplace=True)
    # print(f"deleted the row\n{data}")
    #
    # data.drop("height", axis=1, inplace=True)
    # print(f"deleted the column\n{data}")

    # -------- Renaming a row/column --------
    print(f"{data.head()}\n")
    print(f"{data.tail()}\n")
    print(f"{data.info()}\n")


if __name__ == "__main__":
    main()
