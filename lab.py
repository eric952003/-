import streamlit as st

# 設定網頁標題與圖示
st.set_page_config(page_title="實驗室小助手", page_icon="🧪", layout="centered")
st.title("🧪 實驗室專屬小助手")

# 建立三個分頁
tab1, tab2, tab3 = st.tabs(["💧 溶液稀釋", "⚖️ 固體配藥", "🗂️ 常用 Buffer 配方"])

# ==========================================
# 分頁 1：溶液稀釋 (C1V1 = C2V2)
# ==========================================
with tab1:
    st.header("💧 溶液稀釋計算機")
    st.write("在下方輸入你的原液與目標數值，幫你快速算出要抽多少量！")

    col1, col2, col3 = st.columns(3)
    with col1:
        c1 = st.number_input("原液濃度 (C₁)", min_value=0.0001, value=10.0, format="%f")
    with col2:
        c2 = st.number_input("目標濃度 (C₂)", min_value=0.0001, value=1.0, format="%f")
    with col3:
        v2 = st.number_input("目標體積 (V₂)", min_value=0.0001, value=100.0, format="%f")

    st.write("---")

    if st.button("🧬 開始計算稀釋比例"):
        if c2 > c1:
            st.error("⚠️ 錯誤：目標濃度 (C₂) 不能大於原液濃度 (C₁)！請重新確認。")
        else:
            v1 = (c2 * v2) / c1
            solvent = v2 - v1

            st.success("✅ 計算完成！請依照下方比例配製：")
            res1, res2 = st.columns(2)
            res1.metric("1️⃣ 抽取原液體積 (V₁)", f"{v1:.2f} 單位")
            res2.metric("2️⃣ 加入溶劑體積 (如 ddH₂O)", f"{solvent:.2f} 單位")
            st.info(f"💡 總體積將會剛好是 {v2} 單位。")

# ==========================================
# 分頁 2：固體配藥計算
# ==========================================
with tab2:
    st.header("⚖️ 固體配藥計算機")
    st.write("輸入藥粉的分子量與目標濃度，直接告訴你要去防潮箱秤多少克！")
    
    col_m1, col_m2, col_m3 = st.columns(3)
    with col_m1:
        mw = st.number_input("分子量 (MW, g/mol)", min_value=0.01, value=58.44, help="例如 NaCl 是 58.44")
    with col_m2:
        target_m = st.number_input("目標濃度 (Molarity, M)", min_value=0.0001, value=1.0, format="%f")
    with col_m3:
        target_v_ml = st.number_input("配製體積 (mL)", min_value=1.0, value=1000.0, step=10.0)
        
    st.write("---")
    
    if st.button("⚖️ 開始計算藥粉重量"):
        target_v_l = target_v_ml / 1000  
        weight_g = target_m * target_v_l * mw
        
        st.success("✅ 計算完成！請拿好你的秤量紙和藥匙：")
        st.metric("精準秤取藥粉重量", f"{weight_g:.4f} g")
        st.info(f"💡 貼心提醒：秤好後，請先加入約 **{target_v_ml * 0.8:.0f} mL** 的溶劑攪拌溶解，最後再定容至 **{target_v_ml} mL** 喔！")

# ==========================================
# 分頁 3：常用 Buffer 配方資料庫 (生化擴充版)
# ==========================================
with tab3:
    st.header("🗂️ 常用 Buffer 配方庫")
    st.write("忘記配方了嗎？直接點選你想配製的 Buffer，馬上顯示標準配方！(皆以配製 1 公升為基準)")
    
    # 這裡多加了三個生化/蛋白質相關的配方！
    buffer_choice = st.selectbox("請選擇你要配製的 Buffer 或化學試劑：", 
                                 ["1X PBS (磷酸鹽緩衝生理鹽水)", 
                                  "50X TAE (核酸電泳緩衝液)", 
                                  "LB Broth (大腸桿菌培養基)",
                                  "RIPA Buffer (蛋白質萃取裂解液)",
                                  "10X SDS-PAGE Running Buffer (蛋白質電泳)",
                                  "0.5M EDTA, pH 8.0 (金屬離子螯合劑)"])
    
    st.write("---")
    
    if buffer_choice == "1X PBS (磷酸鹽緩衝生理鹽水)":
        st.subheader("🧬 1X PBS (1 Liter)")
        st.markdown("""
        * **NaCl**: 8.0 g
        * **KCl**: 0.2 g
        * **Na₂HPO₄**: 1.44 g
        * **KH₂PO₄**: 0.24 g
        * **配製步驟**: 將上述藥粉溶於 800 mL ddH₂O 中，用 HCl 調節 pH 值至 7.4，最後加 ddH₂O 定容至 1 L。需 Autoclave。
        """)
        
    elif buffer_choice == "50X TAE (核酸電泳緩衝液)":
        st.subheader("⚡ 50X TAE (1 Liter)")
        st.markdown("""
        * **Tris base**: 242 g
        * **冰醋酸 (Glacial acetic acid)**: 57.1 mL
        * **0.5M EDTA (pH 8.0)**: 100 mL
        * **配製步驟**: 將 Tris base 溶於約 600 mL ddH₂O，加入 EDTA 和冰醋酸，充分攪拌溶解後，加 ddH₂O 定容至 1 L。
        """)
        
    elif buffer_choice == "LB Broth (大腸桿菌培養基)":
        st.subheader("🧫 LB Broth (1 Liter)")
        st.markdown("""
        * **Tryptone (胰蛋白腖)**: 10.0 g
        * **Yeast extract (酵母萃取物)**: 5.0 g
        * **NaCl**: 10.0 g
        * **配製步驟**: 將粉末溶於 800 mL ddH₂O，調整 pH 至 7.0，加 ddH₂O 定容至 1 L。需 Autoclave。
        """)

    elif buffer_choice == "RIPA Buffer (蛋白質萃取裂解液)":
        st.subheader("🥩 RIPA Buffer (1 Liter)")
        st.markdown("""
        * **1M Tris-HCl (pH 7.6)**: 50 mL (最終濃度 50 mM)
        * **NaCl**: 8.76 g (最終濃度 150 mM)
        * **NP-40 或 Triton X-100**: 10 mL (最終濃度 1%)
        * **Sodium deoxycholate (去氧膽酸鈉)**: 5.0 g (最終濃度 0.5%)
        * **SDS**: 1.0 g (最終濃度 0.1%)
        * **配製步驟**: 將上述成份依序加入約 800 mL ddH₂O 中攪拌溶解，最後定容至 1 L。
        * 💡 **貼心提醒**: 使用前記得額外加入 Protease Inhibitor Cocktail (蛋白質酶抑制劑) 以免蛋白質降解！
        """)

    elif buffer_choice == "10X SDS-PAGE Running Buffer (蛋白質電泳)":
        st.subheader("🏃‍♂️ 10X SDS-PAGE Running Buffer (1 Liter)")
        st.markdown("""
        * **Tris base**: 30.3 g
        * **Glycine (甘胺酸)**: 144.0 g
        * **SDS**: 10.0 g
        * **配製步驟**: 將 Tris base 與 Glycine 溶於約 800 mL ddH₂O 中。溶解後再加入 SDS (避免產生過多泡泡)，攪拌均勻後定容至 1 L。
        * 💡 **注意**: 此配方 **不需要** 調節 pH 值 (自然狀態約為 pH 8.3)。
        """)

    elif buffer_choice == "0.5M EDTA, pH 8.0 (金屬離子螯合劑)":
        st.subheader("🧲 0.5M EDTA, pH 8.0 (1 Liter)")
        st.markdown("""
        * **EDTA-Na₂·2H₂O**: 186.1 g
        * **NaOH 固體顆粒 (Pellets)**: 約 18 ~ 20 g
        * **配製步驟**: 
            1. 將 EDTA 粉末加入 800 mL ddH₂O 中，強力攪拌。此時 **完全不會溶解** 是正常的。
            2. 慢慢加入 NaOH 固體顆粒，並持續監測 pH 值。
            3. 當 pH 值接近 8.0 時，EDTA 才會突然清澈溶解！
            4. 溶解後加 ddH₂O 定容至 1 L，並 Autoclave 滅菌。
        """)