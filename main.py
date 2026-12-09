"""怠け心を、ベッドと床の法廷ドラマに変える一文のプログラム。

このエントリーは make.fun のバウンティ
「The Funniest Lazy One-Liner」に向けたもので、
200文字以内の一文で、どれだけ怠けているかを笑いで競う。

発想の出発点は「起きる気はあった」という言い訳である。
ところがベッドが床に対して接近禁止命令を申し立ててしまい、
起き上がるという行為そのものが、命令違反の手伝いに
見えてしまう。語り手はそこで身を引くのだが、その引き方が
「証人になることすら断る」という、動く以前の怠け方なのが要点だ。

家具同士の争い、法的手続きの物々しさ、そして証言拒否という
最小の労働拒否が一文に重なることで、ただ寝ていただけの
話が、小さな裁判の顛末として読めるようになる。

このプログラムは一文を保持し、当事者がベッドと床の
二者であること、結末が証人拒否であることを確かめてから
/output/entry.txt へ書き出す。
"""

from pathlib import Path

ENTRY = (
    "I was going to get up, but my bed filed a restraining order "
    "against the floor and I refused to be a witness."
)


def dispute_parties(text: str) -> tuple[str, str]:
    """接近禁止命令の申立人と相手方を、文中の位置から取り出す。

    旧来の部分文字列チェックと違い、ここでは filed と
    against という手続きの言葉を目印に、誰が誰を訴えたのかを
    順序つきのペアとして返す。主客が入れ替わった文は、
    ベッドに降りる話ではなくなるため別物として扱える。
    """
    lowered = text.lower()
    filed_at = lowered.index(" filed ")
    against_at = lowered.index(" against ")
    plaintiff = lowered[lowered.index("my ") + 3 : filed_at].strip()
    defendant = lowered[against_at + len(" against ") :].split(" and ")[0].strip()
    return plaintiff, defendant


def ending_is_the_smallest_refusal(text: str) -> bool:
    """結末が証人拒否――つまり喋ることすらしない怠け方かを見る。"""
    return text.rstrip(".").endswith("I refused to be a witness")


def court_order_mentions(text: str) -> int:
    """接近禁止命令への言及回数を数え、法的手続きの物々しさを測る。

    この笑いは、ベッドと床の喧嘩が「裁判所の命令」という
    仰々しい形を取ることに宿る。言及が一度きりで文末まで
    保たれていることが、起床拒否を単なる言い訳ではなく
    命令への服従らしく見せる条件になる。
    """
    return text.lower().count("restraining order")


def main() -> None:
    assert dispute_parties(ENTRY) == ("bed", "the floor"), "the dispute must be bed versus floor"
    assert court_order_mentions(ENTRY) == 1, "exactly one restraining order keeps the joke dry"
    assert ENTRY.startswith("I was going to get up, but"), "intent must come before the reversal"
    assert ending_is_the_smallest_refusal(ENTRY), "the witness refusal must close the line"
    assert len(ENTRY) <= 200, "bounty gate: at most 200 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
