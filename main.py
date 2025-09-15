import numpy as np
import pandas as pd


def thing() -> None:
    student_df = pd.DataFrame(
        {
            "student_id": range(1, 6),
            "student_name": ["name1", "name2", "name3", "name4", "name5"],
            "cgpa": np.random.uniform(5, 10, 5),
            "contact": np.random.randint(1111111111, 9999999999, 5, dtype=np.int64),
            "skills": ["skill1", "skill2", "skill3", "skill4", "skill5"],
            "stream": ["stream1", "stream2", "stream3", "stream4", "stream5"],
            "department_id": [1, 2, 3, 4, 5],
        }
    )

    department_df = pd.DataFrame(
        {
            "department_id": [1, 1, 3, 2, 5],
            "department_name": ["dept1", "dept1", "dept3", "dept2", "dept5"],
            "hod": ["hod1", "hod2", "hod3", "hod2", "hod5"],
        }
    )

    # combined_df = pd.merge(student_df, department_df, how="outer", on="department_id")

    combined_df1 = student_df.join(
        department_df.set_index("department_id"), how="outer"
    )

    # print(combined_df)
    print(combined_df1)

    # print(student_df.groupby("cgpa"))


def main():
    thing()


if __name__ == "__main__":
    main()
