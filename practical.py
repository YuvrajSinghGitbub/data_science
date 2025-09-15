# %%
import pandas as pd
import numpy as np

# %%
employee_df = pd.DataFrame({
    "emp_id" : range(1,6),
    "name" : ["name1", "name2", "name3", "name4", "name5"],
    "department" : ["department1", "department1", "department2", "department3", "department2"]
})

salary_df = pd.DataFrame({
    "emp_id": range(1,6,2),
    "salary": [40000, 50000, 45000]
})
emp_salary = employee_df.join(salary_df.set_index("emp_id"), on="emp_id", how="inner")
emp_salary

# %%
emp_salary2 = employee_df.join(salary_df.set_index("emp_id"), on="emp_id", how="left")
emp_salary2
# %%
# Matrix multiplications
mat1 = np.array([[1, 2], [3, 4]])
mat2 = np.array([[5, 6], [7, 8]])

# %%
# multiplication
res1 = mat1 @ mat2
res1
# %%
res1.T

# %%
eigen_vals, eigen_vecs = np.linalg.eig(res1)
print(f"eigen values: {eigen_vals}")
print(f"eigen vectors: {eigen_vecs}")
