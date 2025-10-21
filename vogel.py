import numpy as np

def vogel_method(costs, supply, demand):
    costs = np.array(costs, dtype=float)
    supply = np.array(supply, dtype=float)
    demand = np.array(demand, dtype=float)
    rows, cols = costs.shape
    allocation = np.zeros((rows, cols))

    while np.any(supply > 0) and np.any(demand > 0):
        # Calcular penalizaciones por fila
        row_penalty = []
        for i in range(rows):
            valid = costs[i, demand > 0]
            if supply[i] > 0 and len(valid) >= 2:
                sorted_vals = np.sort(valid)
                row_penalty.append(sorted_vals[1] - sorted_vals[0])
            elif supply[i] > 0 and len(valid) == 1:
                row_penalty.append(valid[0])
            else:
                row_penalty.append(-1)

        # Calcular penalizaciones por columna
        col_penalty = []
        for j in range(cols):
            valid = costs[supply > 0, j]
            if demand[j] > 0 and len(valid) >= 2:
                sorted_vals = np.sort(valid)
                col_penalty.append(sorted_vals[1] - sorted_vals[0])
            elif demand[j] > 0 and len(valid) == 1:
                col_penalty.append(valid[0])
            else:
                col_penalty.append(-1)

        # Seleccionar la penalización mayor
        max_row = max(row_penalty)
        max_col = max(col_penalty)

        if max_row >= max_col:
            i = row_penalty.index(max_row)
            valid_cols = [j for j in range(cols) if demand[j] > 0]
            j = valid_cols[np.argmin(costs[i, valid_cols])]
        else:
            j = col_penalty.index(max_col)
            valid_rows = [i for i in range(rows) if supply[i] > 0]
            i = valid_rows[np.argmin(costs[valid_rows, j])]

        # Asignar cantidad mínima entre oferta y demanda
        qty = min(supply[i], demand[j])
        allocation[i, j] = qty
        supply[i] -= qty
        demand[j] -= qty

    total_cost = np.sum(allocation * costs)
    return allocation, total_cost
