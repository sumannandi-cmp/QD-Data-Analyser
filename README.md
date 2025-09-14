# QD Data Analyser

A Python GUI for analysing Quantum Design (PPMS/SQUID/VSM) measurement data.  
Supports **automatic split of temperature and field-dependent data**, **magnetoresistance (MR)**, and automatic **symmetrization / antisymmetrization**.

## 📥 Download

1. Go to the repository:  
   👉 [QD-Data-Analyser](https://github.com/sumannandi-cmp/QD-Data-Analyser)  

2. Click the green **Code** button and select **Download ZIP**.  

3. Extract the ZIP file to a folder on your computer.  

4. Open a terminal (Command Prompt or PowerShell) in that folder.  

5. Run the application with:
   ```bash
   python app.py
   ```

---

## 📋 Requirements

- Python **3.8+**  
- Numpy
- Scipy
- Matplotlib
- Tkinter

Install Tkinter with:
```bash
pip install tkinter
```

---

## 💻 How to Use

1. Start the application with:
```bash
python app.py
```
2. Import Quantum Design data files from **File → Import**.
3. Click **Update** to split temperature and field-dependent data.  
   - To change **T-tolerance** and **B-tolerance**, go to **Edit**.
4. To export all field or temperature-dependent data, click **Export**.
5. Select single or multiple rows and click **Plot** to see the plots.  
   - Click **Export** below the plot to export the selected data.
6. Click **MR**, **Sym**, and **Asym** to compute magnetoresistance, symmetrization, and antisymmetrization.
   - To change interpolation points, go to **Edit → Interpolation Points**.

---


## 🛠️ Features

- ✅ Import raw data files from Quantum Design instruments
- ✅ Automatic splitting of **temperature dependence** and **field dependence** data
- ✅ Plot **resistivity** and **magnetoresistance (MR)**
- ✅ Automatic **symmetrization** and **antisymmetrization**
- ✅ Export processed data to text files
- ✅ Simple **Tkinter-based GUI**

---

## 📬 Contact

For questions, feedback, or bug reports:

- Email: [suman.nandi121998@gmail.com](mailto:suman.nandi121998@gmail.com)

