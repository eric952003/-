import streamlit as st
import numpy as np
import scipy.stats as stats
import pandas as pd
import math

# 設定網頁標題與圖示
st.set_page_config(
    page_title="NEPtune數理專家", 
    page_icon="🌌", 
    layout="wide"
)

# 標題區塊
st.title("🌌 NEPtune 數理專家")
st.caption("全能型工程數學、實驗數據分析、基礎數學與實驗室運算平台")

# 建立 5 大分頁
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "⚙️ 工程數學專家", 
    "📊 實驗數據與統計分析", 
    "🧮 基礎數學與運算", 
    "🧪 實驗室與化學計算", 
    "🗂️ 常用 Buffer & 數理常用常數"
])

# ==========================================
# 分頁 1：工程數學專家 (高等工程數學)
# ==========================================
with tab1:
    st.header("⚙️ 工程數學運算中心")
    
    eng_choice = st.radio(
        "選擇計算功能：",
        ["矩陣運算 (線性代數)", "多項式求解 (根與導數)", "複數運算 (極座標轉化)"],
        horizontal=True
    )
    st.write("---")
    
    if eng_choice == "矩陣運算 (線性代數)":
        st.subheader("矩陣行列式、逆矩陣與特徵值計算")
        st.write("輸入 2x2 或 3x3 矩陣元素：")
        
        dim = st.radio("選擇矩陣維度", [2, 3], horizontal=True)
        
        if dim == 2:
            col1, col2 = st.columns(2)
            a11 = col1.number_input("A[1,1]", value=1.0)
            a12 = col2.number_input("A[1,2]", value=2.0)
            a21 = col1.number_input("A[2,1]", value=3.0)
            a22 = col2.number_input("A[2,2]", value=4.0)
            matrix = np.array([[a11, a12], [a21, a22]])
        else:
            col1, col2, col3 = st.columns(3)
            a11 = col1.number_input("A[1,1]", value=1.0)
            a12 = col2.number_input("A[1,2]", value=0.0)
            a13 = col3.number_input("A[1,3]", value=0.0)
            a21 = col1.number_input("A[2,1]", value=0.0)
            a22 = col2.number_input("A[2,2]", value=1.0)
            a23 = col3.number_input("A[2,3]", value=0.0)
            a31 = col1.number_input("A[3,1]", value=0.0)
            a32 = col2.number_input("A[3,2]", value=0.0)
            a33 = col3.number_input("A[3,3]", value=1.0)
            matrix = np.array([[a11, a12, a13], [a21, a22, a23], [a31, a32, a33]])

        if st.button("🚀 計算矩陣性質"):
            det = np.linalg.det(matrix)
            st.write("**輸入的矩陣：**")
            st.dataframe(matrix)
            st.metric("行列式 Determinant (det A)", f"{det:.4f}")
            
            if abs(det) > 1e-9:
                inv_matrix = np.linalg.inv(matrix)
                st.write("**逆矩陣 Inverse Matrix (A⁻¹)：**")
                st.dataframe(inv_matrix)
            else:
                st.warning("⚠️ 此矩陣為奇異矩陣 (Singular Matrix)，不存在逆矩陣！")
                
            eigenvalues, eigenvectors = np.linalg.eig(matrix)
            st.write("**特徵值 (Eigenvalues)：**")
            st.write(eigenvalues)

    elif eng_choice == "多項式求解 (根與導數)":
        st.subheader("二次/三次多項式方程求解: $ax^3 + bx^2 + cx + d = 0$")
        c3 = st.number_input("a (x³ 項係數)", value=0.0)
        c2 = st.number_input("b (x² 項係數)", value=1.0)
        c1 = st.number_input("c (x 項係數)", value=-3.0)
        c0 = st.number_input("d (常數項)", value=2.0)
        
        if st.button("🔍 求解方程式"):
            coeffs = [c3, c2, c1, c0]
            # 去除前導零
            while len(coeffs) > 1 and coeffs[0] == 0:
                coeffs.pop(0)
            
            roots = np.roots(coeffs)
            st.success("方程式的根 (Roots)：")
            for idx, r in enumerate(roots, 1):
                if np.isreal(r):
                    st.write(f"**x**$_{idx}$ = {r.real:.4f}")
                else:
                    st.write(f"**x**$_{idx}$ = {r.real:.4f} + {r.imag:.4f}i")

    elif eng_choice == "複數運算 (極座標轉化)":
        st.subheader("複數運算與極座標 (Euler Form) 轉換")
        real = st.number_input("實部 (Real Part, a)", value=3.0)
        imag = st.number_input("虛部 (Imaginary Part, b)", value=4.0)
        
        if st.button("⚡ 計算極座標轉換"):
            z = complex(real, imag)
            r = abs(z)
            theta_rad = np.angle(z)
            theta_deg = np.degrees(theta_rad)
            
            st.success(f"直角坐標形式: **{real} + {imag}i**")
            m1, m2 = st.columns(2)
            m1.metric("振幅/長度 (Magnitude, r)", f"{r:.4f}")
            m2.metric("輻角 (Phase Angle, θ)", f"{theta_deg:.2f}° ({theta_rad:.4f} rad)")
            st.info(f"💡 極座標形式 (Euler's Formula): **{r:.4f} · e^(i · {theta_rad:.4f})**")

# ==========================================
# 分頁 2：實驗數據與統計分析
# ==========================================
with tab2:
    st.header("📊 實驗數據與統計處理中心")
    st.write("請輸入你的多組實驗數據（使用逗點 `,` 分隔數字）：")
    
    raw_data = st.text_area("數據輸入區", value="10.2, 10.5, 9.8, 10.1, 10.3, 9.9, 10.4, 10.0")
    
    if st.button("📈 執行統計分析"):
        try:
            data = np.array([float(x.strip()) for x in raw_data.split(",") if x.strip() != ""])
            n = len(data)
            mean = np.mean(data)
            std_dev = np.std(data, ddof=1)  # 樣本標準差
            sem = std_dev / np.sqrt(n)       # 標準誤差
            cv = (std_dev / mean) * 100 if mean != 0 else 0
            
            # 95% 信心區間
            confidence = 0.95
            h = sem * stats.t.ppf((1 + confidence) / 2., n - 1)
            
            st.subheader("📋 統計分析報告")
            col_s1, col_s2, col_s3, col_s4 = st.columns(4)
            col_s1.metric("樣本數 (N)", f"{n}")
            col_s2.metric("平均值 (Mean, μ)", f"{mean:.4f}")
            col_s3.metric("標準差 (SD, s)", f"{std_dev:.4f}")
            col_s4.metric("變異係數 (CV %)", f"{cv:.2f}%")
            
            col_s5, col_s6 = st.columns(2)
            col_s5.metric("標準誤差 (SEM)", f"{sem:.4f}")
            col_s6.metric("95% 信心區間 (CI)", f"{mean:.4f} ± {h:.4f}")
            
            # 折線圖趨勢展示
            st.subheader("📉 數據點趨勢圖")
            df_chart = pd.DataFrame({"實驗點次數": range(1, n + 1), "測量數值": data})
            st.line_chart(df_chart.set_index("實驗點次數"))
            
        except Exception as e:
            st.error(f"⚠️ 數據解析失敗，請確認是否以逗號正確分隔數字。錯誤訊息: {e}")

# ==========================================
# 分頁 3：基礎數學與運算
# ==========================================
with tab3:
    st.header("🧮 基礎數理快捷工具")
    
    col_b1, col_b2 = st.columns(2)
    
    with col_b1:
        st.subheader("📐 三角函數 (角度/弧度)")
        angle_input = st.number_input("輸入角度 (°)", value=45.0)
        rad = math.radians(angle_input)
        
        st.write(f"* **sin({angle_input}°)** = {math.sin(rad):.4f}")
        st.write(f"* **cos({angle_input}°)** = {math.cos(rad):.4f}")
        st.write(f"* **tan({angle_input}°)** = {math.tan(rad):.4f}" if math.cos(rad) != 0 else "* tan = 無限大")
        
    with col_b2:
        st.subheader("🌲 對數與指數運算")
        log_val = st.number_input("對數輸入值 (x)", min_value=0.0001, value=100.0)
        st.write(f"* **ln(x)** (自然對數) = {math.log(log_val):.4f}")
        st.write(f"* **log₁₀(x)** (常用對數) = {math.log10(log_val):.4f}")
        st.write(f"* **eˣ** (x={angle_input:.1f}) = {math.exp(min(angle_input, 100)):.4f}")

# ==========================================
# 分頁 4：實驗室與化學計算 (保留升級原本的功能)
# ==========================================
with tab4:
    st.header("🧪 實驗室專用計算機")
    lab_tab1, lab_tab2 = st.tabs(["💧 溶液稀釋 (C1V1=C2V2)", "⚖️ 固體配藥 (Molarity)"])
    
    with lab_tab1:
        st.subheader("💧 溶液稀釋計算")
        col1, col2, col3 = st.columns(3)
        c1 = col1.number_input("原液濃度 (C₁)", min_value=0.0001, value=10.0, format="%f")
        c2 = col2.number_input("目標濃度 (C₂)", min_value=0.0001, value=1.0, format="%f")
        v2 = col3.number_input("目標體積 (V₂)", min_value=0.0001, value=100.0, format="%f")
        
        if st.button("🧬 計算稀釋比例"):
            if c2 > c1:
                st.error("⚠️ 錯誤：目標濃度 (C₂) 不能大於原液濃度 (C₁)！")
            else:
                v1 = (c2 * v2) / c1
                solvent = v2 - v1
                st.success("✅ 計算完成：")
                res1, res2 = st.columns(2)
                res1.metric("抽取原液體積 (V₁)", f"{v1:.2f} 單位")
                res2.metric("加入溶劑體積 (如 ddH₂O)", f"{solvent:.2f} 單位")
                
    with lab_tab2:
        st.subheader("⚖️ 固體配藥計算")
        col_m1, col_m2, col_m3 = st.columns(3)
        mw = col_m1.number_input("分子量 (MW, g/mol)", min_value=0.01, value=58.44)
        target_m = col_m2.number_input("目標濃度 (M)", min_value=0.0001, value=1.0, format="%f")
        target_v_ml = col_m3.number_input("配製體積 (mL)", min_value=1.0, value=1000.0)
        
        if st.button("⚖️ 計算藥粉重量"):
            weight_g = target_m * (target_v_ml / 1000) * mw
            st.success("✅ 計算完成：")
            st.metric("精準秤取藥粉重量", f"{weight_g:.4f} g")

# ==========================================
# 分頁 5：常用 Buffer 配方與物理/化學常數
# ==========================================
with tab5:
    st.header("🗂️ 實驗室 Buffer 與數理常用常數庫")
    
    sub_tab1, sub_tab2 = st.tabs(["🧫 常用 Buffer 配方", "⚛️ 物理與化學常數"])
    
    with sub_tab1:
        buffer_choice = st.selectbox(
            "請選擇 Buffer：", 
            ["1X PBS", "50X TAE", "LB Broth", "RIPA Buffer", "0.5M EDTA (pH 8.0)"]
        )
        if buffer_choice == "1X PBS":
            st.markdown("  * **NaCl**: 8.0 g\n  * **KCl**: 0.2 g\n  * **Na₂HPO₄**: 1.44 g\n  * **KH₂PO₄**: 0.24 g\n  * 定容至 1 L，調整 pH 至 7.4。")
        elif buffer_choice == "50X TAE":
            st.markdown("  * **Tris base**: 242 g\n  * **冰醋酸**: 57.1 mL\n  * **0.5M EDTA (pH 8.0)**: 100 mL\n  * 定容至 1 L。")
        elif buffer_choice == "LB Broth":
            st.markdown("  * **Tryptone**: 10.0 g\n  * **Yeast extract**: 5.0 g\n  * **NaCl**: 10.0 g\n  * 定容至 1 L，Autoclave 滅菌。")
        elif buffer_choice == "RIPA Buffer":
            st.markdown("  * **1M Tris-HCl (pH 7.6)**: 50 mL\n  * **NaCl**: 8.76 g\n  * **NP-40 / Triton X-100**: 10 mL\n  * **Sodium deoxycholate**: 5.0 g\n  * **SDS**: 1.0 g\n  * 定容至 1 L。")
        elif buffer_choice == "0.5M EDTA (pH 8.0)":
            st.markdown("  * **EDTA-Na₂·2H₂O**: 186.1 g\n  * **NaOH 顆粒**: 約 18-20 g (需要調到 pH 8.0 才會完全溶解！)\n  * 定容至 1 L。")

    with sub_tab2:
        st.subheader("⚛️ 常用物理與數理常數表")
        const_df = pd.DataFrame({
            "常數名稱": ["亞佛加厥常數 (N_A)", "普朗克常數 (h)", "理想氣體常數 (R)", "光速 (c)", "重力加速度 (g)", "圓周率 (π)"],
            "數值": ["6.02214076 × 10²³", "6.62607015 × 10⁻³⁴", "8.314462618", "2.99792458 × 10⁸", "9.80665", "3.14159265"],
            "單位": ["mol⁻¹", "J·s", "J/(mol·K)", "m/s", "m/s²", "無維度"]
        })
        st.table(const_df)
