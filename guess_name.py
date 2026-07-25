import streamlit as st
import random

# --- 页面配置 ---
st.set_page_config(
    page_title="猜数字大挑战", 
    page_icon="🎲",
    layout="centered"
)

# --- 标题与介绍 ---
st.title("🔢 猜数字大挑战 V3.0")
st.info("规则：我已经想好了一个 **1 到 100** 之间的整数，看看你能几次猜中？", icon="ℹ️")

# --- 侧边栏：游戏控制 ---
with st.sidebar:
    st.header("⚙️ 控制面板")
    
    # 初始化游戏状态
    if 'target_number' not in st.session_state:
        st.session_state.target_number = random.randint(1, 100)
        st.session_state.attempts = 0
        st.session_state.min_range = 1   # 动态范围下限
        st.session_state.max_range = 100 # 动态范围上限
        st.session_state.game_over = False
        st.session_state.history = [] # 记录猜测历史

    # 显示当前状态
    st.metric(label="当前尝试次数", value=st.session_state.attempts)
    
    # 重新开始按钮
    if st.button("🔄 重新开始新游戏", use_container_width=True):
        st.session_state.target_number = random.randint(1, 100)
        st.session_state.attempts = 0
        st.session_state.min_range = 1  
        st.session_state.max_range = 100 
        st.session_state.game_over = False
        st.session_state.history = []
        st.rerun()

    st.divider()
    st.caption("开发者: Aryating")
    st.caption("版本: v3.1 (UI Enhanced)")

# --- 主游戏逻辑 ---

# 如果游戏结束了，显示结果
if st.session_state.get('game_over', False):
    st.success(f"🎉 **恭喜你！答案就是 {st.session_state.target_number}！**")
    st.info(f"你总共用了 **{st.session_state.attempts}** 次机会。")
    
    # 简单的性能评价
    if st.session_state.attempts <= 5:
        st.balloons() # 撒花特效
        st.write("🏆 **太神了！** 你是读心术大师吗？")
    elif st.session_state.attempts <= 8:
        st.write("🥈 **很棒！** 你的二分法运用得很熟练。")
    else:
        st.write("🥉 **不错！** 坚持就是胜利。")
        
    st.stop() # 游戏结束，停止执行下面的输入框

# 游戏进行中：输入区域
col1, col2 = st.columns([3, 1])

with col1:
    user_guess = st.number_input(
        "请输入你的猜测 (1-100):", 
        min_value=1, 
        max_value=100, 
        step=1,
        key="input_box"
    )

with col2:
 # 增加一点顶部 padding 让它垂直居中
    st.markdown("<div style='margin-top: 24px;'>", unsafe_allow_html=True)
    submit_button = st.button("🚀 提交猜测", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# 处理提交逻辑
if submit_button:
    # 增加次数
    st.session_state.attempts += 1
    current_attempts = st.session_state.attempts
    
    target = st.session_state.target_number
    
    if user_guess == target:
        # 猜对了
        st.session_state.game_over = True
        st.rerun() # 重新运行以显示结果页
        
    elif user_guess < target:
        st.warning(f"📉 **{user_guess} 太小了！** 再大一点。 (第 {current_attempts} 次)")
         # 更新动态范围下限
        if user_guess > st.session_state.min_range:
            st.session_state.min_range = user_guess + 1
    else:
        st.warning(f"📈 **{user_guess} 太大了！** 再小一点。 (第 {current_attempts} 次)")
         # 更新动态范围上限
        if user_guess < st.session_state.max_range:
            st.session_state.max_range = user_guess - 1