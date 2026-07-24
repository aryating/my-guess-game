import streamlit as st
import random

st.title("猜数字游戏 V3.0修正版")

if 'target' not in st.session_state:
    st.session_state.target = random.randint(1, 100)
    st.session_state.message = "我想好了一个1-100之间的数字,快来猜猜看!"
    st.session_state.count = 0 # 新增:记录猜测次数
    st.session_state.game_over = False # 新增:标记游戏是否结束

st.sidebar.title("游戏设置")
st.sidebar.info("电脑已经想好了一个1到100之间的秘密数字. \n请在主界面输入你的猜测!")

if st.sidebar.button("开始新游戏"):
    st.session_state.target = random.randint(1, 100)
    st.session_state.message = "新游戏开始!秘密数字已更新."

#  侧边栏:显示战绩
st.sidebar.metric("当前猜测次数", st.session_state.count)
if st.sidebar.button("重新开始"):
    # 点击后清空所有状态,下次循环会自动重新生成数字
    st.session_state.clear()
    st.rerun()  # 强制刷新页面
# 只有游戏没结束时,猜显示输入框和按钮 
if not st.session_state.game_over: 
    # 1. 先画输入框
    guess = st.number_input("请输入你的猜测(1-100):", min_value=1, max_value=100, step=1)

    # 2. 在画按钮
    #  注意:我们把判断逻辑放在了按钮被点击之后
    if st.button("提交猜测"):
        # 只有当按钮被点击时,才会执行下面的判断

        if guess < st.session_state.target:
            st.session_state.count += 1 
            st.warning("猜小了,再大一点") 

        elif guess > st.session_state.target:
            st. session_state.count += 1
            st.error("猜大了,再小一点")

        else: 
            # 猜对了,提示会出现在这里(也就是按钮的下方)
            st.balloons()  # 撒花特效
            st.success(f"恭喜你!答案就是{st.session_state.target}!")
            st.info(f"你总共猜了{st.session_state.count}次.")
            st.info("点击侧边栏的开始新游戏按钮继续吧.")

