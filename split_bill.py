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


def settle(members, expenses):
    """產生轉帳清單：每次由欠最多的人付給應收最多的人。"""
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


if __name__ == "__main__":
    print(f"總花費：{total_cost(EXPENSES)} 元")
    for name, share in split_shares(MEMBERS, EXPENSES).items():
        print(f"{name} 應分攤：{share} 元")
    for name, value in balances(MEMBERS, EXPENSES).items():
        print(f"{name} 差額：{value:+d} 元")
    for debtor, creditor, amount in settle(MEMBERS, EXPENSES):
        print(f"{debtor} 付給 {creditor} {amount} 元")
