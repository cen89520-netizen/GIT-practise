"""旅遊分帳小工具：記錄誰先付了多少錢，計算每人該分攤的金額。"""

MEMBERS = ["小安", "小柏", "小晴"]
EXPENSES = [
    {"payer": "小安", "item": "民宿", "amount": 3600},
    {"payer": "小柏", "item": "晚餐", "amount": 1250},
    {"payer": "小晴", "item": "車票", "amount": 850},
]


def total_cost(expenses):
    return sum(e["amount"] for e in expenses)


def split_shares(members, expenses):
    """平均分攤；除不盡的零頭由排在前面的人各多付 1 元。"""
    base, extra = divmod(total_cost(expenses), len(members))
    return {m: base + (1 if i < extra else 0) for i, m in enumerate(members)}


def balances(members, expenses):
    """已付金額減去應分攤金額：正數可收回，負數要補錢。"""
    result = {m: -share for m, share in split_shares(members, expenses).items()}
    for e in expenses:
        result[e["payer"]] += e["amount"]
    return result


def validate(members, expenses):
    """檢查名單與帳目，避免算出錯誤的轉帳結果。"""
    if not members or len(set(members)) != len(members):
        raise ValueError("成員名單不可空白或重複")
    for e in expenses:
        if e["payer"] not in members:
            raise ValueError(f"付款人不在名單中：{e['payer']}")
        if type(e["amount"]) is not int or e["amount"] <= 0:
            raise ValueError(f"金額必須是正整數：{e['item']}")


def settle(members, expenses):
    """產生轉帳清單：每次由欠最多的人付給應收最多的人。"""
    validate(members, expenses)
    left = balances(members, expenses)
    transfers = []
    while any(left.values()):
        debtor = min(left, key=left.get)
        creditor = max(left, key=left.get)
        amount = min(-left[debtor], left[creditor])
        left[debtor] += amount
        left[creditor] -= amount
        transfers.append((debtor, creditor, amount))
    return transfers


def make_report(members, expenses):
    """整理成一份可以直接貼到群組的分帳報告。"""
    validate(members, expenses)
    lines = [f"總花費：{total_cost(expenses)} 元（{len(members)} 人）", "", "【每人狀況】"]
    shares = split_shares(members, expenses)
    for name, value in balances(members, expenses).items():
        lines.append(f"{name}：應分攤 {shares[name]} 元，差額 {value:+d} 元")
    lines += ["", "【轉帳方式】"]
    transfers = settle(members, expenses)
    lines += [f"{d} 付給 {c} {a} 元" for d, c, a in transfers] or ["不用轉帳"]
    return "\n".join(lines)


if __name__ == "__main__":
    print(make_report(MEMBERS, EXPENSES))
