import streamlit as st
import random

# ------------------------
# 初期化
# ------------------------
if "step" not in st.session_state:
    st.session_state.step = 0
    st.session_state.answers = []
    st.session_state.questions = []

# ------------------------
# 質問データ（修正版）
# ------------------------
base_questions = [
    ("やすみじかん、なにしてる？", [
        "A はしりまわってあそぶ",
        "B みんなのようすを見てうごく",
        "C すわってしずかにあそぶ",
        "D きぶんであそびかえる"
    ]),
    ("ともだちとけんかしたら？", [
        "A すぐいいかえす",
        "B いちどきいてからはなす",
        "C あまり気にしない",
        "D あいてにあわせてかえる"
    ]),
    ("ゲームでだいじなのは？", [
        "A はやくかつこと",
        "B まけないこと",
        "C ながくつづけること",
        "D あいてにあわせること"
    ]),
    ("しゅくだいはどうする？", [
        "A いっきにおわらせる",
        "B ていねいにやる",
        "C すこしずつやる",
        "D きぶんでやりかたをかえる"
    ]),
    ("あたらしいあそびをするときは？", [
        "A すぐやってみる",
        "B ルールを見てからやる",
        "C ゆっくりなれる",
        "D みんなにあわせる"
    ]),
]

extra_questions = [
    ("ヒーローになるなら？", [
        "A こうげきでたたかう",
        "B まもりながらたたかう",
        "C ずっとがんばる",
        "D なんでもできる"
    ]),
    ("すきなどうぶつは？", [
        "A ライオン",
        "B ゾウ",
        "C カメ",
        "D サル"
    ]),
    ("ちからをもらうなら？", [
        "A いっしゅんでつよい",
        "B なんでもまもる",
        "C ずっとつづく",
        "D なんでもできる"
    ]),
]

# ------------------------
# 質問生成
# ------------------------
def generate_questions():
    q = base_questions.copy()
    q.append(random.choice(extra_questions))
    random.shuffle(q)
    return q

# ------------------------
# 判定（同点対策あり）
# ------------------------
def get_result(answers):
    count = {"A":0, "B":0, "C":0, "D":0}
    for a in answers:
        count[a] += 1

    max_score = max(count.values())
    top_types = [k for k, v in count.items() if v == max_score]

    # 同点ならバランス
    if len(top_types) > 1:
        return "バランス"

    result = top_types[0]

    if result == "A":
        return "アタック"
    elif result == "B":
        return "ディフェンス"
    elif result == "C":
        return "スタミナ"
    else:
        return "バランス"

# ------------------------
# トップ画面
# ------------------------
if st.session_state.step == 0:
    st.title("🌀 ベイブレードしんだん")
    st.write("キミにぴったりのタイプをみつけよう！")

    if st.button("▶ スタート！"):
        st.session_state.questions = generate_questions()
        st.session_state.answers = []
        st.session_state.step = 1

# ------------------------
# 質問画面
# ------------------------
elif st.session_state.step <= len(st.session_state.questions):

    q_index = st.session_state.step - 1
    question, options = st.session_state.questions[q_index]

    st.write(f"Q{st.session_state.step} / {len(st.session_state.questions)}")
    st.subheader(question)

    st.radio("", options, key=f"q_{q_index}")

    if st.button("つぎへ"):
        selected = st.session_state[f"q_{q_index}"]
        st.session_state.answers.append(selected[0])
        st.session_state.step += 1

# ------------------------
# 結果画面
# ------------------------
else:
    result = get_result(st.session_state.answers)

    st.title("🎉 けっか！")

    if result == "アタック":
        st.header("💥 アタックタイプ！")
        st.write("ドカンと決める！はやくうごいて勝つ！")

        st.image("https://m.media-amazon.com/images/I/61MpAh-qOsL._AC_SY450_.jpg", width=200)
        st.write("ドランソード")
        st.link_button("これにする！", "https://www.amazon.co.jp")

        st.image("https://m.media-amazon.com/images/I/715NtHVPy-L._AC_SY450_.jpg", width=200)
        st.write("フェニックスウイング")
        st.link_button("これにする！", "https://www.amazon.co.jp")

    elif result == "ディフェンス":
        st.header("🛡 ディフェンスタイプ！")
        st.write("まもってチャンス！あいてのこうげきをうける！")

        st.image("https://m.media-amazon.com/images/I/61N7ksTpjhL._AC_SY450_.jpg", width=200)
        st.write("ナイトフォートレス")
        st.link_button("これにする！", "https://www.amazon.co.jp")

        st.image("https://m.media-amazon.com/images/I/71AMNY-FmqL._AC_SY450_.jpg", width=200)
        st.write("レオンクレスト")
        st.link_button("これにする！", "https://www.amazon.co.jp")

    elif result == "スタミナ":
        st.header("🔄 スタミナタイプ！")
        st.write("さいごまでぐるぐる！ながくがんばる！")

        st.image("https://m.media-amazon.com/images/I/61qO6OBNzBL._AC_SY450_.jpg", width=200)
        st.write("ウィザードアーク")
        st.link_button("これにする！", "https://www.amazon.co.jp")

        st.image("https://m.media-amazon.com/images/I/61aJExH96+L._AC_SY450_.jpg", width=200)
        st.write("ヘルズサイズ")
        st.link_button("これにする！", "https://www.amazon.co.jp")

    else:
        st.header("⚡ バランスタイプ！")
        st.write("なんでもできる！あいてにあわせる！")

        st.image("https://m.media-amazon.com/images/I/61WEAT7WNKL._AC_SY450_.jpg", width=200)
        st.write("エンペラーマイト")
        st.link_button("これにする！", "https://www.amazon.co.jp")

        st.image("https://m.media-amazon.com/images/I/712keT+tMML._AC_SY450_.jpg", width=200)
        st.write("スコーピオスピア")
        st.link_button("これにする！", "https://www.amazon.co.jp")

    if st.button("🔁 もういちどやる"):
        st.session_state.step = 0