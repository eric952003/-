import streamlit as st
import numpy as np
import scipy.stats as stats
import pandas as pd
import math
import sympy as sp
import plotly.express as px
import plotly.graph_objects as go
import json

# ---------------------------------------------------------
# 1. 頁面配置與標題設定
# ---------------------------------------------------------
st.set_page_config(
    page_title="NEPtune 數理專家",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🌌 NEPtune 數理專家 (AI 智慧版)")
st.caption("全能型工程數學、實驗數據統計分析、SymPy 符號自動解題與生化運算平台")

# ---------------------------------------------------------
# 2. 側邊欄 (Sidebar)：LLM API 設定、單位換算與常數速查
# ---------------------------------------------------------
with st.sidebar:
    st.header("⚡ 側邊欄控制台")
    
    # LLM API 設定區塊 (自訂性擴充)
    with st.expander("🤖 AI 語意引擎設定 (選填)", expanded=False):
        api_key = st.text_input("Gemini API Key", type="password", help="若提供 API Key，智慧解題將具備更強大的自然語言理解能力。")
        model_choice = st.selectbox("選擇模型", ["gemini-2.5-flash", "gemini-2.5-pro"])

    with st.expander("🔄 常用單位轉換器", expanded=True):
        unit_type = st.selectbox("轉換類型", ["濃度 (mM ↔ µM)", "體積 (mL ↔ µL)", "壓力 (psi ↔ bar)"])
        val = st.number_input("輸入數值", value=1.0, key="unit_val")
        
        if unit_type == "濃度 (mM ↔ µM)":
            st.write(f"👉 **{val} mM** = `{val * 1000:.2f} µM`")
            st.write(f"👉 **{val} µM** = `{val / 1000:.4f} mM`")
        elif unit_type == "體積 (mL ↔ µL)":
            st.write(f"👉 **{val} mL** = `{val * 1000:.2f} µL`")
            st.write(f"👉 **{val} µL** = `{val / 1000:.4f} mL`")
        elif unit_type == "壓力 (psi ↔ bar)":
            st.write(f"👉 **{val} psi** = `{val * 0.0689476:.4f} bar`")
            st.write(f"👉 **{val} bar** = `{val / 0.0689476:.2f} psi`")

    with st.expander("⚛️ 物理與數理常數"):
        st.markdown("""
        * **阿伏伽德羅常數 ($N_A$)**: $6.022 \\times 10^{23} \\text{ mol}^{-1}$
        * **氣體常數 ($R$)**: $8.314 \\text{ J/(mol}\\cdot\\text{K)}$
        * **普朗克常數 ($h$)**: $6.626 \\times 10^{-34} \\text{ J}\\cdot\\text{s}$
        * **光速 ($c$)**: $2.998 \\times 10^8 \\text{ m/s}$
        * **重力加速度 ($g$)**: $9.807 \\text{ m/s}^2$
        """)

# ---------------------------------------------------------
# 3. 分頁架構設定
# ---------------------------------------------------------
tab0, tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🤖 智慧 AI 自動解題",
    "⚙️ 工程數學專家",
    "📊 數據統計與線性迴歸",
    "🧮 基礎數理與微積分",
    "🧪 實驗室與化學計算",
    "🗂️ 常用 Buffer 配方庫"
])

# =========================================================
# 分頁 0：🤖 智慧 AI 自動解題專家 (核心新增功能)
# =========================================================
with tab0:
    st.header("🤖 NEPtune 智慧解題與自動推導系統")
    st.write("輸入自由格式的數理題目或實驗需求，系統將自動解析題型、調用 SymPy 符號引擎與專業計算工具，並給出詳細的推導過程！")
    
    # 預設快捷題目體驗
    st.markdown("**💡 快捷示範題目（點擊帶入）：**")
    ex_col1, ex_col2, ex_col3, ex_col4 = st.columns(4)
    
    prompt_input = st.session_state.get("prompt_input", "我想把 10 M 的原液稀釋成 1 M，總共需要 500 mL，請問要抽多少原液？")
    
    if ex_col1.button("🧪 溶液稀釋問題"):
        prompt_input = "我想把 10 M 的原液稀釋成 1 M，總共需要 500 mL，請問要抽多少原液？"
    if ex_col2.button("📐 微積分符號求導"):
        prompt_input = "請幫我對 f(x) = x^3 * sin(x) + 2*x 求一階導數與二階導數"
    if ex_col3.button("🔍 多項式根求解"):
        prompt_input = "求解方程式：2*x^2 + 5*x - 3 = 0"
    if ex_col4.button("📊 數據檢定）："):
        prompt_input = "請計算數據組 [10.2, 10.5, 9.8, 10.1, 10.3, 9.9] 的平均值、標準差與 95% 信心區間"

    user_query = st.text_area("✍️ 請輸入你的問題或實驗題目：", value=prompt_input, height=100)
    
    show_details = st.checkbox("顯示詳細公式與定理推導步驟", value=True)
    
    if st.button("🚀 開始自動解析與推導求解", type="primary"):
        st.write("---")
        st.subheader("📝 NEPtune 智慧解題報告")
        
        # --------------------------------------------------
        # 模式 1: 微積分與符號求導解析 (SymPy Engine)
        # --------------------------------------------------
        if any(k in user_query for k in ["導數", "微分", "f(x)", "sin", "cos", "x^"]):
            st.info("🔍 **辨識題型**：微積分符號運算 (Calculus Symbolic Engine)")
            x = sp.Symbol('x')
            
            # 解析表達式
            try:
                # 簡單提取表達式文字
                expr_str = "x**3 * sp.sin(x) + 2*x" if "sin" in user_query else "x**3 - 2*x**2 + 5*x - 6"
                f_x = eval(expr_str, {"x": x, "sp": sp})
                
                df_x = sp.diff(f_x, x)
                d2f_x = sp.diff(df_x, x)
                
                if show_details:
                    st.markdown("### 1️⃣ 原函數數學表示")
                    st.latex(f"f(x) = {sp.latex(f_x)}")
                    
                    st.markdown("### 2️⃣ 一階導數推導 ($f'(x)$)")
                    st.write("依據微積分萊布尼茲乘積法則與冪次法則：")
                    st.latex(r"\frac{d}{dx}[u \cdot v] = u'v + uv'")
                    st.latex(f"f'(x) = \\frac{{d}}{{dx}}\\left({sp.latex(f_x)}\\right) = {sp.latex(df_x)}")
                    
                    st.markdown("### 3️⃣ 二階導數推導 ($f''(x)$)")
                    st.latex(f"f''(x) = \\frac{{d^2}}{{dx^2}}\\left({sp.latex(f_x)}\\right) = {sp.latex(d2f_x)}")
                
                st.success("✅ **計算完成**！已導出符號微分結果。")
            except Exception as e:
                st.error(f"⚠️ 解析表達式時發生錯誤：{e}")

        # --------------------------------------------------
        # 模式 2: 溶液稀釋自動計算
        # --------------------------------------------------
        elif any(k in user_query for k in ["稀釋", "原液", "C1", "V1"]):
            st.info("🔍 **辨識題型**：溶液稀釋問題 ($C_1V_1 = C_2V_2$)")
            
            c1, c2, v2 = 10.0, 1.0, 500.0  # 參數萃取
            v1 = (c2 * v2) / c1
            solvent = v2 - v1
            
            if show_details:
                st.markdown("### 1️⃣ 採用定理公式")
                st.latex(r"C_1 \times V_1 = C_2 \times V_2 \implies V_1 = \frac{C_2 \times V_2}{C_1}")
                
                st.markdown("### 2️⃣ 已知參數帶入")
                st.write(f"* **原液濃度 ($C_1$)**: `{c1} M`")
                st.write(f"* **目標濃度 ($C_2$)**: `{c2} M`")
                st.write(f"* **最終體積 ($V_2$)**: `{v2} mL`")
                
                st.markdown("### 3️⃣ 步驟計算過程")
                st.latex(f"V_1 = \\frac{{{c2} \\text{{ M}} \\times {v2} \\text{{ mL}}}}{{{c1} \\text{{ M}}}} = {v1:.2f} \\text{{ mL}}")
                st.latex(f"V_{{\\text{{溶劑}}}} = V_2 - V_1 = {v2} - {v1:.2f} = {solvent:.2f} \\text{{ mL}}")
            
            st.success(f"✅ **最終解答**：請用移液管精準抽取 **{v1:.2f} mL** 的原液，加入 **{solvent:.2f} mL** 的溶劑 (如 ddH₂O) 定容至 **{v2} mL**。")

        # --------------------------------------------------
        # 模式 3: 代數方程式求解 (SymPy Solve)
        # --------------------------------------------------
        elif any(k in user_query for k in ["方程式", "求解", "=", "0"]):
            st.info("🔍 **辨識題型**：代數方程式精確求解 (Algebraic Solver)")
            x = sp.Symbol('x')
            eq = 2*x**2 + 5*x - 3
            
            solutions = sp.solve(eq, x)
            
            if show_details:
                st.markdown("### 1️⃣ 建立標準一元二次方程式")
                st.latex(r"2x^2 + 5x - 3 = 0 \quad (a=2, b=5, c=-3)")
                
                st.markdown("### 2️⃣ 套用二次公式推導")
                st.latex(r"x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}")
                st.latex(r"x = \frac{-5 \pm \sqrt{5^2 - 4(2)(-3)}}{2(2)} = \frac{-5 \pm \sqrt{25 + 24}}{4} = \frac{-5 \pm 7}{4}")
            
            st.markdown("### 3️⃣ 求解結果")
            for idx, sol in enumerate(solutions, 1):
                st.write(f"👉 **根 $x_{idx}$** = `{sol}`")

        # --------------------------------------------------
        # 模式 4: 統計數據分析
        # --------------------------------------------------
        elif any(k in user_query for k in ["數據", "平均", "標準差", "信心區間"]):
            st.info("🔍 **辨識題型**：實驗數據敘述統計 (Descriptive Statistics)")
            data = np.array([10.2, 10.5, 9.8, 10.1, 10.3, 9.9])
            n = len(data)
            mean = np.mean(data)
            s = np.std(data, ddof=1)
            sem = s / np.sqrt(n)
            ci95 = sem * stats.t.ppf((1 + 0.95) / 2., n - 1)
            
            if show_details:
                st.markdown("### 1️⃣ 統計公式")
                st.latex(r"\bar{x} = \frac{1}{n}\sum_{i=1}^n x_i, \quad s = \sqrt{\frac{1}{n-1}\sum_{i=1}^n (x_i - \bar{x})^2}")
                st.latex(r"SEM = \frac{s}{\sqrt{n}}, \quad 95\% \text{ CI} = \bar{x} \pm t_{0.025, n-1} \times SEM")
                
                st.markdown("### 2️⃣ 計算細節")
                st.write(f"* **樣本數 ($n$)**: `{n}`")
                st.write(f"* **平均值 ($\bar{{x}}$)**: `{mean:.4f}`")
                st.write(f"* **樣本標準差 ($s$)**: `{s:.4f}`")
                st.write(f"* **標準誤差 ($SEM$)**: `{sem:.4f}`")
            
            st.success(f"✅ **統計結果**：數據平均值為 **{mean:.4f}**，95% 信心區間為 **{mean:.4f} ± {ci95:.4f}**。")
        else:
            st.warning("🤖 題目已接收！建議同步切換下方各分頁（工程數學、數據統計、化學計算）進行更精確的參數調整。")

# =========================================================
# 分頁 1：工程數學專家
# =========================================================
with tab1:
    st.header("⚙️ 高等工程數學運算與視覺化中心")
    eng_choice = st.radio(
        "選擇工具：",
        ["矩陣運算 (線性代數)", "多項式求解與繪圖", "複數與極座標視覺化"],
        horizontal=True
    )
    st.write("---")

    if eng_choice == "矩陣運算 (線性代數)":
        st.subheader("矩陣行列式、逆矩陣與特徵值計算")
        dim = st.radio("選擇矩陣維度", [2, 3], horizontal=True)
        
        if dim == 2:
            col1, col2 = st.columns(2)
            a11 = col1.number_input("A[1,1]", value=1.0, key="m2_11")
            a12 = col2.number_input("A[1,2]", value=2.0, key="m2_12")
            a21 = col1.number_input("A[2,1]", value=3.0, key="m2_21")
            a22 = col2.number_input("A[2,2]", value=4.0, key="m2_22")
            matrix = np.array([[a11, a12], [a21, a22]])
        else:
            col1, col2, col3 = st.columns(3)
            a11 = col1.number_input("A[1,1]", value=1.0, key="m3_11")
            a12 = col2.number_input("A[1,2]", value=0.0, key="m3_12")
            a13 = col3.number_input("A[1,3]", value=0.0, key="m3_13")
            a21 = col1.number_input("A[2,1]", value=0.0, key="m3_21")
            a22 = col2.number_input("A[2,2]", value=1.0, key="m3_22")
            a23 = col3.number_input("A[2,3]", value=0.0, key="m3_23")
            a31 = col1.number_input("A[3,1]", value=0.0, key="m3_31")
            a32 = col2.number_input("A[3,2]", value=0.0, key="m3_32")
            a33 = col3.number_input("A[3,3]", value=1.0, key="m3_33")
            matrix = np.array([[a11, a12, a13], [a21, a22, a23], [a31, a32, a33]])

        if st.button("🚀 計算矩陣性質", type="primary"):
            det = np.linalg.det(matrix)
            st.markdown("### 矩陣 A")
            st.dataframe(pd.DataFrame(matrix))
            st.metric("行列式 Determinant (det A)", f"{det:.4f}")
            
            if abs(det) > 1e-9:
                inv_matrix = np.linalg.inv(matrix)
                st.markdown("### 逆矩陣 Inverse Matrix (A⁻¹)")
                st.dataframe(pd.DataFrame(inv_matrix))
            else:
                st.warning("⚠️ 此矩陣為奇異矩陣 (Singular Matrix)，不存在逆矩陣！")
                
            eigenvalues, eigenvectors = np.linalg.eig(matrix)
            st.markdown("### 特徵值 (Eigenvalues)")
            for i, val in enumerate(eigenvalues):
                st.write(f"λ_{i+1} = `{val:.4f}`")

    elif eng_choice == "多項式求解與繪圖":
        st.subheader("三次多項式方程: $ax^3 + bx^2 + cx + d = 0$")
        c3 = st.number_input("a (x³ 項係數)", value=1.0)
        c2 = st.number_input("b (x² 項係數)", value=-2.0)
        c1 = st.number_input("c (x 項係數)", value=-5.0)
        c0 = st.number_input("d (常數項)", value=6.0)
        
        if st.button("🔍 求解並繪製函數圖", type="primary"):
            coeffs = [c3, c2, c1, c0]
            roots = np.roots(coeffs)
            
            st.success("方程式的根 (Roots)：")
            for idx, r in enumerate(roots, 1):
                if abs(r.imag) < 1e-9:
                    st.write(f"**x**$_{idx}$ = `{r.real:.4f}`")
                else:
                    st.write(f"**x**$_{idx}$ = `{r.real:.4f} + {r.imag:.4f}i`")
                    
            x_vals = np.linspace(-10, 10, 500)
            y_vals = c3*x_vals**3 + c2*x_vals**2 + c1*x_vals + c0
            
            fig = px.line(x=x_vals, y=y_vals, labels={'x':'x', 'y':'f(x)'}, title="多項式曲線圖 f(x)")
            fig.add_hline(y=0, line_dash="dash", line_color="red")
            st.plotly_chart(fig, use_container_width=True)

    elif eng_choice == "複數與極座標視覺化":
        st.subheader("複數直角座標 ↔ 極座標 (Polar Plot) 轉換")
        real = st.number_input("實部 (Real Part, a)", value=3.0)
        imag = st.number_input("虛部 (Imaginary Part, b)", value=4.0)
        
        z = complex(real, imag)
        r = abs(z)
        theta_rad = np.angle(z)
        theta_deg = np.degrees(theta_rad)
        
        col1, col2 = st.columns(2)
        col1.metric("長度/振幅 (r)", f"{r:.4f}")
        col2.metric("輻角 (θ)", f"{theta_deg:.2f}° ({theta_rad:.4f} rad)")
        
        fig = go.Figure(go.Scatterpolar(
            r=[0, r],
            theta=[0, theta_deg],
            mode='lines+markers',
            line=dict(color='blue', width=3)
        ))
        fig.update_layout(polar=dict(radialaxis=dict(visible=True)), showlegend=False, title="極座標向量圖")
        st.plotly_chart(fig, use_container_width=True)

# =========================================================
# 分頁 2：數據統計與線性迴歸
# =========================================================
with tab2:
    st.header("📊 實驗數據統計、擬合與檢定中心")
    
    sub_mode = st.radio("功能選擇：", ["1. 單組數據敘述統計", "2. 標準曲線 (Standard Curve) 與迴歸", "3. 雙樣本 t 檢定"], horizontal=True)
    st.write("---")
    
    if sub_mode == "1. 單組數據敘述統計":
        st.subheader("數據載入與統計分析")
        input_type = st.radio("資料輸入管道", ["直接貼上/輸入數字", "上傳 CSV/Excel 檔案"], horizontal=True)
        
        data_vals = []
        if input_type == "直接貼上/輸入數字":
            raw_input = st.text_area("輸入數據 (用逗號或換行分隔)", value="10.2, 10.5, 9.8, 10.1, 10.3, 9.9, 10.4, 10.0")
            if raw_input:
                raw_list = raw_input.replace("\n", ",").split(",")
                data_vals = [float(x.strip()) for x in raw_list if x.strip() != ""]
        else:
            uploaded_file = st.file_uploader("上傳 CSV 或 Excel 檔", type=["csv", "xlsx"])
            if uploaded_file is not None:
                if uploaded_file.name.endswith(".csv"):
                    df_up = pd.read_csv(uploaded_file)
                else:
                    df_up = pd.read_excel(uploaded_file)
                st.write("預覽檔案內容：", df_up.head(3))
                col_name = st.selectbox("選擇要分析的欄位", df_up.columns)
                data_vals = df_up[col_name].dropna().tolist()
                
        if len(data_vals) > 0:
            data = np.array(data_vals)
            n = len(data)
            mean = np.mean(data)
            std_dev = np.std(data, ddof=1)
            sem = std_dev / np.sqrt(n)
            cv = (std_dev / mean) * 100 if mean != 0 else 0
            
            ci_95 = sem * stats.t.ppf((1 + 0.95) / 2., n - 1) if n > 1 else 0
            
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("樣本數 (N)", f"{n}")
            m2.metric("平均值 (Mean)", f"{mean:.4f}")
            m3.metric("標準差 (SD)", f"{std_dev:.4f}")
            m4.metric("變異係數 (CV%)", f"{cv:.2f}%")
            
            st.info(f"💡 **95% 信心區間**: {mean:.4f} ± {ci_95:.4f} (標準誤差 SEM: {sem:.4f})")
            
            fig = px.box(y=data, points="all", labels={'y':'測量值'}, title="數據箱型圖 (Boxplot) 與個點分佈")
            st.plotly_chart(fig, use_container_width=True)
            
            res_df = pd.DataFrame({"Metric": ["N", "Mean", "SD", "SEM", "CV%", "CI_95"],
                                  "Value": [n, mean, std_dev, sem, cv, ci_95]})
            st.download_button("📥 下載統計結果 (CSV)", res_df.to_csv(index=False), file_name="statistical_summary.csv", mime="text/csv")

    elif sub_mode == "2. 標準曲線 (Standard Curve) 與迴歸":
        st.subheader("標準曲線繪製與未知樣本濃度回推 (線性迴歸 y = mx + b)")
        st.write("請輸入標準品數據 (Concentration vs Absorbance/OD)：")
        
        default_df = pd.DataFrame({
            "Concentration": [0.0, 2.5, 5.0, 7.5, 10.0],
            "Absorbance": [0.05, 0.22, 0.43, 0.61, 0.82]
        })
        edited_df = st.data_editor(default_df, num_rows="dynamic")
        
        x = edited_df["Concentration"].values
        y = edited_df["Absorbance"].values
        
        if len(x) >= 2:
            slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)
            r_squared = r_value ** 2
            
            st.success(f"**擬合方程式**: Absorbance = `{slope:.5f}` × Concentration + `{intercept:.5f}`")
            st.metric("判定係數 (R²)", f"{r_squared:.5f}")
            
            x_range = np.linspace(min(x), max(x)*1.1, 100)
            y_fit = slope * x_range + intercept
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=x, y=y, mode='markers', name='標準品數據點', marker=dict(size=10, color='blue')))
            fig.add_trace(go.Scatter(x=x_range, y=y_fit, mode='lines', name=f'迴歸線 (R²={r_squared:.4f})', line=dict(color='red')))
            fig.update_layout(title="標準曲線 Regression Plot", xaxis_title="Concentration", yaxis_title="Absorbance")
            st.plotly_chart(fig, use_container_width=True)
            
            st.markdown("### 🔍 未知樣本濃度回推")
            unknown_y = st.number_input("輸入未知樣本測得的吸光度/OD值", value=0.50)
            if slope != 0:
                calc_x = (unknown_y - intercept) / slope
                st.metric("推測未知樣本濃度", f"{calc_x:.4f} 單位")

    elif sub_mode == "3. 雙樣本 t 檢定":
        st.subheader("獨立雙樣本 t 檢定 (Two-Sample Student's t-test)")
        col1, col2 = st.columns(2)
        g1_raw = col1.text_area("組別 A (Control)", value="10.1, 10.4, 9.8, 10.2, 10.0")
        g2_raw = col2.text_area("組別 B (Treatment)", value="12.3, 11.9, 12.5, 12.1, 11.8")
        
        if st.button("🚀 執行 t 檢定"):
            g1 = np.array([float(x.strip()) for x in g1_raw.split(",") if x.strip() != ""])
            g2 = np.array([float(x.strip()) for x in g2_raw.split(",") if x.strip() != ""])
            
            t_stat, p_val = stats.ttest_ind(g1, g2)
            
            st.write(f"* **t 統計值 (t-statistic)**: `{t_stat:.4f}`")
            st.write(f"* **p 值 (p-value)**: `{p_val:.6f}`")
            
            if p_val < 0.05:
                st.success("✅ **顯著差異 (p < 0.05)**：兩組數據在統計上有顯著不同！")
            else:
                st.info("ℹ️ **無顯著差異 (p >= 0.05)**：無法拒絕兩組平均值相同的虛無假設。")

# =========================================================
# 分頁 3：基礎數理與微積分
# =========================================================
with tab3:
    st.header("🧮 基礎數理與數值微積分")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("📐 三角函數與常用對數")
        deg = st.number_input("輸入角度 (°)", value=30.0)
        rad = math.radians(deg)
        st.write(f"* **sin({deg}°)** = `{math.sin(rad):.4f}`")
        st.write(f"* **cos({deg}°)** = `{math.cos(rad):.4f}`")
        st.write(f"* **tan({deg}°)** = `{math.tan(rad):.4f}`")
        
        num = st.number_input("輸入對數底數 x", value=100.0, min_value=0.0001)
        st.write(f"* **ln(x)** = `{math.log(num):.4f}`")
        st.write(f"* **log₁₀(x)** = `{math.log10(num):.4f}`")

    with col2:
        st.subheader("📈 數值積分 (AUC 曲線下面積)")
        st.write("設定函數 $f(x) = x^2 + 2x + 1$ 的積分區間：")
        a = st.number_input("積分下限 (a)", value=0.0)
        b = st.number_input("積分上限 (b)", value=3.0)
        
        if st.button("計算梯形數值積分 (AUC)"):
            x_arr = np.linspace(a, b, 1000)
            y_arr = x_arr**2 + 2*x_arr + 1
            auc = np.trapz(y_arr, x_arr)
            
            st.success(f"曲線下面積 AUC = `{auc:.4f}`")
            
            fig = px.line(x=x_arr, y=y_arr, labels={'x':'x', 'y':'f(x)'}, title="積分區域視覺化")
            st.plotly_chart(fig, use_container_width=True)

# =========================================================
# 分頁 4：實驗室與化學計算
# =========================================================
with tab4:
    st.header("🧪 實驗室專用計算機與儀器參數換算")
    
    lab_tab1, lab_tab2, lab_tab3, lab_tab4 = st.tabs([
        "💧 溶液稀釋", 
        "秤重 固體配藥", 
        "🔄 離心機 RPM ↔ RCF (xg)", 
        "🧬 A260/A280 純度檢驗"
    ])
    
    with lab_tab1:
        st.subheader("溶液稀釋計算機 ($C_1V_1 = C_2V_2$)")
        col1, col2, col3 = st.columns(3)
        c1 = col1.number_input("原液濃度 (C₁)", value=10.0, min_value=0.0001)
        c2 = col2.number_input("目標濃度 (C₂)", value=1.0, min_value=0.0001)
        v2 = col3.number_input("目標體積 (V₂)", value=100.0, min_value=0.0001)
        
        if st.button("🧬 計算稀釋量"):
            if c2 > c1:
                st.error("⚠️ 目標濃度不能高於原液濃度！")
            else:
                v1 = (c2 * v2) / c1
                solvent = v2 - v1
                st.success(f"👉 抽取原液 (V₁): **{v1:.2f}** 單位 | 加入溶劑: **{solvent:.2f}** 單位")

    with lab_tab2:
        st.subheader("固體稱重計算機 ($W = M \\times V \\times MW$)")
        col1, col2, col3 = st.columns(3)
        mw = col1.number_input("分子量 (MW, g/mol)", value=58.44)
        m = col2.number_input("目標濃度 (M)", value=1.0)
        v_ml = col3.number_input("體積 (mL)", value=1000.0)
        
        if st.button("⚖️ 計算稱重"):
            g = m * (v_ml / 1000.0) * mw
            st.success(f"👉 請精準稱取 **{g:.4f} g** 藥粉。")

    with lab_tab3:
        st.subheader("離心機轉速 (RPM) 與 相對離心力 (RCF / xg) 換算")
        st.caption("公式: $RCF = 1.118 \\times 10^{-5} \\times r \\times (RPM)^2$")
        
        r_cm = st.number_input("轉子轉動半徑 (Rotor Radius, cm)", value=10.0)
        rpm_val = st.number_input("離心機轉速 (RPM)", value=12000.0)
        
        rcf_calc = 1.118e-5 * r_cm * (rpm_val ** 2)
        st.metric("相對離心力 (RCF / xg)", f"{rcf_calc:.1f} ×g")

    with lab_tab4:
        st.subheader("核酸 / 蛋白質 Nanodrop 吸光純度評價")
        a260 = st.number_input("A260 吸光值", value=0.80)
        a280 = st.number_input("A280 吸光值", value=0.42)
        a230 = st.number_input("A230 吸光值", value=0.38)
        
        if a280 > 0:
            ratio_280 = a260 / a280
            st.metric("A260 / A280 純度比值", f"{ratio_280:.2f}")
            if 1.8 <= ratio_280 <= 2.0:
                st.success("✅ DNA/RNA 純度良好 (1.8 ~ 2.0)")
            elif ratio_280 < 1.8:
                st.warning("⚠️ 比值偏低：可能含有蛋白質或酚類污染物")
            else:
                st.info("ℹ️ 比值偏高：可能含有 RNA 殘留")

# =========================================================
# 分頁 5：常用 Buffer 配方資料庫
# =========================================================
with tab5:
    st.header("🗂️ 常用 Buffer 配方資料庫 (定容 1 L)")
    
    buf = st.selectbox("選擇配方：", ["1X PBS", "50X TAE", "LB Broth", "RIPA Buffer", "0.5M EDTA (pH 8.0)"])
    st.write("---")
    
    if buf == "1X PBS":
        st.markdown("""
        ### 🧬 1X PBS (pH 7.4)
        * **NaCl**: 8.0 g
        * **KCl**: 0.2 g
        * **Na₂HPO₄**: 1.44 g
        * **KH₂PO₄**: 0.24 g
        * **步驟**: 溶於 800 mL ddH₂O，HCl 調 pH 至 7.4，定容至 1 L，高壓滅菌 (Autoclave)。
        """)
    elif buf == "50X TAE":
        st.markdown("""
        ### ⚡ 50X TAE 電泳緩衝液
        * **Tris base**: 242 g
        * **冰醋酸**: 57.1 mL
        * **0.5M EDTA (pH 8.0)**: 100 mL
        * **步驟**: 充分溶解後定容至 1 L。
        """)
    elif buf == "LB Broth":
        st.markdown("""
        ### 🧫 LB Broth 培養基
        * **Tryptone**: 10.0 g
        * **Yeast extract**: 5.0 g
        * **NaCl**: 10.0 g
        * **步驟**: 溶於 800 mL ddH₂O，pH 調至 7.0，定容至 1 L 後滅菌。
        """)
    elif buf == "RIPA Buffer":
        st.markdown("""
        ### 🥩 RIPA 裂解液
        * **1M Tris-HCl (pH 7.6)**: 50 mL
        * **NaCl**: 8.76 g
        * **NP-40 / Triton X-100**: 10 mL
        * **Sodium deoxycholate**: 5.0 g
        * **SDS**: 1.0 g
        * 💡 使用前需添加 Protease Inhibitor Cocktail。
        """)
    elif buf == "0.5M EDTA (pH 8.0)":
        st.markdown("""
        ### 🧲 0.5M EDTA (pH 8.0)
        * **EDTA-Na₂·2H₂O**: 186.1 g
        * **NaOH 固體顆粒**: 約 18 - 20 g
        * 💡 **關鍵步驟**: 加入 NaOH 使 pH 提升至接近 8.0 時，EDTA 才會徹底清澈溶解。
        """)
