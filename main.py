import random
import streamlit as st

if  'state' not in st.session_state:
    st.session_state.state = 'ready'
if 'stu' not in st.session_state:
    st.session_state.stu = []
if 'stunum' not in st.session_state:
    st.session_state.stunum = 0
if 'space' not in st.session_state:
    st.session_state.space = 0
if 'teacher' not in st.session_state:
    st.session_state.teacher = []
if 'teachernum' not in st.session_state:
    st.session_state.teachernum = 0
if 'ta' not in st.session_state:
    st.session_state.ta = False
if 'sobad' not in st.session_state:
    st.session_state.sobad = False

if st.session_state.state == 'ready':
    st.title("特教生最大容許量計算機", width= "stretch", text_alignment= "center")
    with st.container(border= True):
        st.subheader("按按鈕就可以開始了!")
        if st.button("那就開始ㄅ", width= "content"):
            st.session_state.state = 'start'
            st.rerun()

if st.session_state.state == 'start':
    if st.button("開始計算"):
        if st.session_state.stunum == 0:
            st.error("挖靠吧沒有學生喔?!")
        elif st.session_state.space == 0:
            st.error("欸幹你教室呢???")
        elif st.session_state.teachernum == 0:
            st.error("沒有老師的話肯定會出事的")
        else:
            st.session_state.state = 'cal'
            st.rerun()
    with st.container(border= True):
        st.subheader("1.班級學生對環境敏感程度")

        col1, col2 = st.columns(2)
        with col1:
            if st.button("再一個學生"):
                st.session_state.stunum += 1
                st.session_state.stu.append(10)
                st.rerun()
        with col2:
            st.subheader(f"現在有{st.session_state.stunum}個學生")

        if st.button("少一個學生"):
            if st.session_state.stunum > 0:
                st.session_state.stunum -= 1
                st.session_state.stu.pop(st.session_state.stunum - 1)
                st.rerun()
            else:
                st.warning("你有學生嗎你就刪")


        for i in range(st.session_state.stunum):
            st.session_state.stu[i] = st.slider(f"{i+1}號學生",min_value=10, max_value=100, value=st.session_state.stu[i])

    st.divider()

    with st.container(border= True):
        st.subheader("2.教室空間")
        if st.button("我不知道"):
            st.session_state.sobad = True
            if st.session_state.sobad:
                st.error("臭小子別鬧了")
        st.session_state.space = st.slider("大概多少坪?",min_value=0, max_value=100, value=st.session_state.space)

    st.divider()

    with st.container(border=True):

        st.subheader("3.老師們與他們的年資")

        col3, col4 = st.columns(2)
        with col3:
            if st.button("再一個老師"):
                    st.session_state.teachernum += 1
                    st.session_state.teacher.append(0)
                    st.rerun()
        with col4:
            st.subheader(f"現在有{st.session_state.teachernum}個老師")

        if st.button("少一個老師"):
                if st.session_state.teachernum > 0:
                    st.session_state.teachernum -= 1
                    st.session_state.teacher.pop(st.session_state.teachernum - 1)
                    st.rerun()
                else:
                    st.warning("你有老師嗎你就刪")
        
        for i in range(st.session_state.teachernum):
            st.session_state.teacher[i] = st.slider(f"{i+1}號老師ㄉ年資",min_value=0, max_value=50, value=st.session_state.teacher[i])

    st.divider()

    st.session_state.ta = st.toggle("4.有助理嗎")

if st.session_state.state == 'cal':
    stuannoy = sum(st.session_state.stu)* 0.1
    teasur = sum(t + 10 for t in st.session_state.teacher) * st.session_state.teachernum* 10
    if st.session_state.ta:
        ta = 2
    else:
        ta = 1
    idx = (stuannoy) / ((st.session_state.space / st.session_state.stunum)* teasur* ta)
    enidx = idx *2.5
    #st.subheader(f"這間教室的負荷指數是{round(enidx*100, 2)}%")

    st.divider()

    occr = 0
    bigoccr = 0
    if enidx < 1:
        occr = 0.03 + (enidx ** 1.5) * 0.12
        bigoccr = 0.00001
    else:
        occr = 0.005 * (enidx ** 2)
        bigoccr = 0.00005
    waste = 0
    onewaste = []
    for i in range(200):
        waste = 0
        for j in range(140):
            ifocc = random.random()
            ifbigocc = random.random()
            if ifocc > occr:
                waste += 5
            if ifbigocc > bigoccr:
                waste += 30
        onewaste.append(waste/140)

    avgwaste = sum(onewaste) / 200
    #st.subheader(f"平均一學期損失時間:{round(avgwaste, 2)}分鐘")
    #st.subheader(f"也就是{round(avgwaste/50, 2)}節課")
    if st.session_state.sobad:
        st.warning("哼")

    c1, c2, c3 = st.columns(3)
    c1.metric("班級負荷指數", f"{round(enidx * 100, 1)}%")
    c2.metric("平均每學期損失", f"{round(avgwaste, 1)} 分鐘")
    c3.metric("換算教學進度損失", f"{round(avgwaste / 50, 1)} 節課")

    if enidx < 0.8:
        st.success("🟢 安全：目前師資與空間配置充足，能穩定承接學生需求。")
    elif enidx <= 1.0:
        st.warning("🟡 緊繃：已接近班級承載上限，建議留意突發情緒連鎖反應。")
    else:
        st.error("🔴 超載：教學現場已超過負荷上限，強烈建議增派助理員或調整編班！")

    chart_data = {
    "模擬學期編號": list(range(1, len(onewaste) + 1)),
    "損失分鐘數": onewaste
    }
    st.scatter_chart(chart_data, x ="模擬學期編號", y = "損失分鐘數")
    st.write(f"最高單學期損失：**{round(max(onewaste), 2)} 分鐘**（約 {round(max(onewaste)/50, 1)} 節課）")
    st.write(f"最低單學期損失：**{round(min(onewaste), 2)} 分鐘**")

    if st.button("讓我算算其他教室"):
        st.session_state.state = 'start'
        st.rerun()