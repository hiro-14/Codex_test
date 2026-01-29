import random


HAND_OPTIONS = ("グー", "チョキ", "パー")
WIN_RULES = {
    ("グー", "チョキ"),
    ("チョキ", "パー"),
    ("パー", "グー"),
}


def prompt_player() -> str:
    while True:
        print("じゃんけんをします。手を選んでください。")
        print("0: グー  1: チョキ  2: パー")
        choice = input("番号を入力してください: ").strip()
        if choice.isdigit() and int(choice) in range(len(HAND_OPTIONS)):
            return HAND_OPTIONS[int(choice)]
        print("入力が正しくありません。0〜2の番号で入力してください。")


def judge(player: str, computer: str) -> str:
    if player == computer:
        return "あいこです。"
    if (player, computer) in WIN_RULES:
        return "あなたの勝ちです！"
    return "あなたの負けです。"


def play_round() -> None:
    player_hand = prompt_player()
    computer_hand = random.choice(HAND_OPTIONS)
    print(f"あなた: {player_hand}  コンピュータ: {computer_hand}")
    print(judge(player_hand, computer_hand))


def main() -> None:
    print("シンプルじゃんけんゲームへようこそ！")
    while True:
        play_round()
        again = input("もう一回遊びますか？ (y/n): ").strip().lower()
        if again not in {"y", "yes"}:
            print("遊んでくれてありがとう！")
            break


if __name__ == "__main__":
    main()
