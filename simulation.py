# Copyright (c) 2026 Masaki Ito
# SPDX-License-Identifier: MIT
#
# 本プログラムは資源配分の評価方法を説明するための
# 仮想モデルであり、実測データによる検証は行っていません。
#
# 実際の災害対応、避難判断、設備配置等の
# 意思決定に直接使用することは推奨しません。
#
# 本プログラムは無保証で提供されます。
# 詳細はLICENSEファイルをご参照ください。

import numpy as np
from itertools import product
print("注意：本計算は仮想条件による試算です。")
print("実際の災害対応への適用精度は未検証です。")

# ========================================
# 入力条件（A:住宅、B:医療、C:工業）
# ========================================
S = np.array([50000., 30000., 70000.])  # 面積 m2
d0 = np.array([.4, .3, .5])             # 初期水深 m
z = np.array([.10, .15, 0.])            # 地盤標高 m
R0 = np.array([800., 450., 1250.])      # 自然排水 m3/h
I0 = np.array([300., 180., 420.])       # 外部流入 m3/h
A = np.array([3e8, 2e8, 5e8])          # 資産額 円
c = np.array([1e5, 1.8e5, 3.5e5])      # 間接損失 円/h

K = np.array([[0,   100, 150],
              [100,   0, 100],
              [150, 100,   0.]])       # 通水係数 m2/h

Q = 30 * 60 * .8                      # 実効能力 m3/h
damage = .189                        # 初期資産被害率
dt = .1                              # 時間刻み h
Tmax = 72                            # 評価期間 h

# 3台の全配分
X = [x for x in product(range(4), repeat=3)
     if sum(x) == 3]


# ========================================
# 浸水・被害シミュレーション
# ========================================
def simulate(x, scale=1., dt=.1):

    x = np.array(x)
    V = S * d0
    T = np.zeros(3)

    for k in range(round(Tmax / dt)):

        t = k * dt
        d = V / S
        H = z + d

        # 外部流入：6時間で減少
        I = I0 * max(0, 1 - t / 6)

        # 自然排水
        R = scale * R0 * d / d0

        # ポンプ排水：1時間後に開始
        P = (Q * x * np.clip((d - .01) / .09, 0, 1)
             if t >= 1 - 1e-9 else np.zeros(3))

        # 地域間流量（行：流出元、列：流入先）
        F = K * np.maximum(H[:, None] - H[None, :], 0)

        # 利用可能水量を超える流出を制限
        out = R + P + F.sum(axis=1)
        a = np.minimum(1, np.divide(
            V / dt + I, out,
            out=np.ones(3), where=out > 0))

        F *= a[:, None]

        # 水量保存式
        Vnew = np.maximum(0, V + dt * (
            I - a * (R + P)
            + F.sum(axis=0) - F.sum(axis=1)))

        dn = Vnew / S

        # 水深10cm超の時間を累積
        # 閾値を横切る区間は線形補間
        both = (d > .1) & (dn > .1)
        cross = (d > .1) != (dn > .1)

        frac = np.divide(
            np.maximum(d, dn) - .1,
            np.abs(d - dn),
            out=np.zeros(3), where=cross)

        T += dt * (both + cross * np.clip(frac, 0, 1))
        V = Vnew

    # 直接被害＋間接被害
    L = A * damage + c * T

    return T, L


# ========================================
# 全探索・感度分析
# ========================================
for scale in [.5, 1., 1.5]:

    L0 = simulate((0, 0, 0), scale, dt)[1].sum()

    results = []

    for x in X:
        T, L = simulate(x, scale, dt)
        results.append((x, T, L.sum(), T[1] <= 12))

    feasible = [r for r in results if r[3]]

    print("\n自然排水能力：", scale * 100, "%")
    print(f"ポンプなし：{L0:,.0f} 円")

    if not feasible:
        print("実行可能解なし")
        continue

    Lmin = min(r[2] for r in feasible)
    benefit = L0 - Lmin

    print(f"最小被害額：{Lmin:,.0f} 円")
    print(f"最大軽減額：{benefit:,.0f} 円")

    for x, T, L, ok in sorted(results, key=lambda r: r[2]):

        eta = (100 * (L0 - L) / benefit
               if benefit > 0 else np.nan)

        group = ("対象外" if not ok else
                 "未定義" if benefit <= 0 else
                 "I" if eta >= 90 else
                 "II" if eta >= 60 else "III")

        print(
            x,
            np.round(T, 2),
            f"{L:,.0f} 円",
            f"{eta:.2f} %",
            group
        )
