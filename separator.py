
import numpy as np

class DataSplitter:
    @staticmethod
    def temp(app):
        data = np.empty((0, 3), float)
        for i in app.tv1.get_children():
            data = np.vstack((data, np.array(app.tv1.item(i)['values']).astype(float)))
        if data.size == 0:
            app.output1 = []
            app.output2 = []
            app.index1 = []
            app.index2 = []
            return

        temperature = data[:, 0]
        field = data[:, 1]
        resistance = data[:, 2]


        field_tolerance = app.B_tol
        min_block_length = 10
        block_start = 0
        B = np.empty((0, 3), float)
        app.output1 = []
        app.index1 = []

        for i in range(1, len(data)):
            if abs(field[i] - field[i - 1]) > field_tolerance:
                block_end = i
                if block_end - block_start >= min_block_length:
                    temp_blo = temperature[block_start:block_end]
                    diff = np.sign(np.diff(temp_blo))
                    turns = np.where(diff[:-1] != diff[1:])[0] + 1
                    parts = np.split(np.arange(len(temp_blo)), turns)
                    for j in range(0, len(parts), 2):
                        if j + 1 < len(parts):
                            parts[j] = np.append(parts[j], parts[j + 1][0])
                            parts[j + 1] = parts[j + 1][1:]
                    idx_groups = [p for p in parts if len(p) > 0]
                    for j in idx_groups:
                        temp_block = temp_blo[j]
                        res_block = resistance[block_start:block_end][j]
                        field_val = np.mean(field[block_start:block_end][j])
                        app.output1.append(np.column_stack((temp_block, res_block)))
                        app.index1.append(np.arange(block_start, block_end)[j])
                        B = np.vstack((B, np.array([field_val, temp_block[0], temp_block[-1]])))
                block_start = i


        if len(data) - block_start >= min_block_length:
            temp_block = temperature[block_start:]
            res_block = resistance[block_start:]
            field_val = np.mean(field[block_start:])
            app.output1.append(np.column_stack((temp_block, res_block)))
            B = np.vstack((B, np.array([field_val, temp_block[0], temp_block[-1]])))


        for item in app.tv2.get_children():
            app.tv2.delete(item)
        for row in np.round(B, 2):
            app.tv2.insert("", "end", values=(row[0], row[1], row[2]))


        temp_tolerance = app.T_tol
        min_block_length = 10
        block_start = 0
        T = np.empty((0, 3), float)
        app.output2 = []
        app.index2 = []

        for i in range(1, len(data)-1):
            if abs(temperature[i] - temperature[i - 1]) > temp_tolerance:
                block_end = i
                if block_end - block_start >= min_block_length:
                    field_blo = field[block_start:block_end]
                    diff = np.sign(np.diff(field_blo))
                    turns = np.where(diff[:-1] != diff[1:])[0] + 1
                    parts = np.split(np.arange(len(field_blo)), turns)
                    for j in range(0, len(parts), 2):
                        if j + 1 < len(parts):
                            parts[j] = np.append(parts[j], parts[j + 1][0])
                            parts[j + 1] = parts[j + 1][1:]
                    idx_groups = [p for p in parts if len(p) > 0]
                    for j in idx_groups:
                        field_block = field_blo[j]
                        res_block = resistance[block_start:block_end][j]
                        temp_val = np.mean(temperature[block_start:block_end][j])
                        app.output2.append(np.column_stack((field_block, res_block)))
                        app.index2.append(np.arange(block_start, block_end)[j])
                        T = np.vstack((T, np.array([temp_val, field_block[0], field_block[-1]])))
                block_start = i


        if len(data) - block_start >= min_block_length:
            field_block = field[block_start:]
            res_block = resistance[block_start:]
            temp_val = np.mean(temperature[block_start:])
            app.output2.append(np.column_stack((field_block, res_block)))
            T = np.vstack((T, np.array([temp_val, field_block[0], field_block[-1]])))


        for item in app.tv3.get_children():
            app.tv3.delete(item)
        for row in np.round(T, 2):
            app.tv3.insert("", "end", values=(row[0], row[1], row[2]))
