from flask import Flask, request, render_template
from datetime import datetime
import random # ランダムデータ作成のためのライブラリ

app = Flask(__name__)

# リスト
results_table = [5, 1, 3, 2, 4]

# 占いのメッセージ
MESSAGES = {
    5: "何をやってもうまくいく日。☝[[[☎言☎]]]☝ ",
    4: "良い流れが来ています。(*^^)v",
    3: "温泉に行きましょう。風呂は命の洗濯よ ",
    2: "今日は尻上がり。夕方から期待。(´_ゝ｀)",
    1: "今日は慎重に。何やってもダメな日。T﹏T ",
}

ERROR_MESSAGE = "入力不備で占えませんでした"

#　(運勢,CSSクラス)
RANK_LABELS = {
    5: ("大吉", "daikichi"),
    4: ("中吉", "chukichi"),
    3: ("小吉", "shokichi"),
    2: ("末吉", "suekichi"),
    1: ("凶", "kyo"),
}

# 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出し
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route('/janken/play', methods=["POST"])
def janken_play():

    # <input type="text" id="your_name" name="name">
    name = request.form.get("name")
    if not name:
        name = "名無しさん"

    is_win = False

    # <input type="radio" id="hand_rock" value="rock" name="hand">
    # <input type="radio" id="hand_scissor" value="scissor" name="hand">
    # <input type="radio" id="hand_paper" value="paper" name="hand">
    hand = request.form.get("hand", None)
    is_settai = request.form.get("is_settai")

    if is_settai:
        is_win = True
        if hand == None:
                hand = "rock"
                cpu = "scissor"
                result_message = "{}の勝ち".format(name)
        else:
            if hand == "rock":
                cpu = "scissor"
                result_message = "{}の勝ち".format(name)
            elif hand == "scissor":
                cpu = "paper"
                result_message = "{}の勝ち".format(name)
            elif hand == "paper":
                cpu = "rock"
                result_message = "{}の勝ち".format(name)
    else:
        # リストの中からランダムに選ぶ
        cpu = random.choice(["rock", "scissor", "paper"])

        # じゃんけん処理
        if hand == cpu:
            result_message = "あいこ"
        else:
            if hand == "rock":
                if cpu == "scissor":
                    result_message = "{}の勝ち".format(name)
                    is_win = True
                else:
                    result_message = "{}の負け".format(name)
            elif hand == "scissor":
                if cpu == "paper":
                    result_message = "{}の勝ち".format(name)
                    is_win = True
                else:
                    result_message = "{}の負け".format(name)
            elif hand == "paper":
                if cpu == "rock":
                    result_message = "{}の勝ち".format(name)
                    is_win = True
                else:
                    result_message = "{}の負け".format(name)
            else:
                result_message = "後出しはダメです。"

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    # return render_template('janken_play.html',result_message=result_message,name=name,hand=hand,cpu=cpu)
    return render_template('janken_play.html',result_message=result_message,name=name,hand=hand,cpu=cpu, is_win=is_win)

def calc_fortune(name, birthday_str):
    """入力チェック"""
    # 入力不備
    if not name:
        return 1, ERROR_MESSAGE

    # 入力不備
    try:
        birth_date = datetime.strptime(birthday_str, "%Y-%m-%d")
        birth_int = int(birth_date.strftime("%Y%m%d"))
    except (TypeError, ValueError):
        return 1, ERROR_MESSAGE

    # 現在日付を yyyyMMdd 形式の整数にする
    today_int = int(datetime.now().strftime("%Y%m%d"))

    diff = abs(today_int - birth_int)
    index = (diff * len(name)) % 5

    uranai_rank = results_table[index]
    return uranai_rank, MESSAGES[uranai_rank]

@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')

@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    name = request.form.get("name", "").strip()
    birthday_str = request.form.get("birthday", "")

    uranai_rank, message = calc_fortune(name, birthday_str)
    rank, rank_class = RANK_LABELS[uranai_rank]

    return render_template(
        'uranai_play.html',
        name=name, result=uranai_rank, rank=rank,
        rank_class=rank_class, message=message,
    )

if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)