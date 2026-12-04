#!/usr/bin/env python3
"""标定攻击吞吐，把 BP 换算成墙钟。

本脚本不依赖本库其他模块，也不依赖 TransferAttack 代码。它只回答一个问题：
在这台机器、这个配置下，跑完一条完整攻击平均每秒处理几张图。有了这个数，
`BP` 才能换算成小时；没有这个数，任何「约 X 小时」都是猜的。

三条口径，与 `thoughts/evaluation-protocol.md` 的「成本」一节一致：

- 每个 (T, N) 组合单独标：N 大时每 BP 附带一次变换，吞吐会掉，不能共用一个数。
- 量端到端吞吐（图/秒），不是单次反传耗时：后者漏掉变换与循环开销。
- 数是这台机器这个配置的，不是全局常量。换机器、换 batch、换模型都要重跑。

用法：

    python wiki/scripts/calibrate.py
    python wiki/scripts/calibrate.py --grid 10x1,10x30,300x1 --batch 25
    python wiki/scripts/calibrate.py --device cpu --batch 4 --grid 2x1

输出一张 Markdown 表：每行一个配置，含 BP/秒、图/秒（整条攻击）、1000 图折算时长。
把它贴进实验记录即可；不要贴进猜想页，猜想页只放 BP。
"""
from __future__ import annotations

import argparse
import statistics
import time

import torch
import torch.nn.functional as F
from torchvision.models import resnet50, vit_b_16


def build_model(name: str, device: torch.device):
    if name == "resnet50":
        model = resnet50(weights=None)
    elif name == "vit_b_16":
        model = vit_b_16(weights=None)
    else:
        raise SystemExit(f"不认识的模型 {name}，可选 resnet50 / vit_b_16")
    return model.to(device).eval()


def build_grids(n: int, size: int, device: torch.device, shift: float = 0.1):
    """预生成 n 个亚像素平移的采样网格，模拟输入变换类方法的每步开销。

    真实实现通常也预生成并缓存网格，所以构造开销不计入计时；这里保持一致。
    """
    grids = []
    for _ in range(n):
        dx = (torch.rand(1).item() * 2 - 1) * shift
        dy = (torch.rand(1).item() * 2 - 1) * shift
        theta = torch.tensor(
            [[[1.0, 0.0, dx], [0.0, 1.0, dy]]], dtype=torch.float32, device=device
        )
        grids.append(F.affine_grid(theta, (1, 3, size, size), align_corners=False))
    return grids


def one_step(model, x, grids, alpha, batch, size):
    """走一步，返回更新后的输入。N=1 时就是一次反传。"""
    x = x.detach().requires_grad_(True)
    if not grids:
        logits = model(x)
        (grad,) = torch.autograd.grad(logits.sum(), x)
    else:
        grads = []
        for grid in grids:
            view = F.grid_sample(
                x, grid.expand(batch, -1, -1, -1),
                align_corners=False, padding_mode="reflection",
            )
            logits = model(view)
            (g,) = torch.autograd.grad(logits.sum(), x)
            grads.append(g)
        grad = torch.stack(grads).mean(0)
    x = (x + alpha * grad.sign()).clamp(0, 1)
    return x.detach()


def measure(model, device, batch, size, steps, n_copies, alpha, repeats, warmup):
    grids = build_grids(n_copies, size, device) if n_copies > 1 else []
    x = torch.rand(batch, 3, size, size, device=device)

    for _ in range(warmup):
        y = x
        for _ in range(steps):
            y = one_step(model, y, grids, alpha, batch, size)
    if device.type == "cuda":
        torch.cuda.synchronize()

    times = []
    for _ in range(repeats):
        y = x
        if device.type == "cuda":
            torch.cuda.synchronize()
        t0 = time.perf_counter()
        for _ in range(steps):
            y = one_step(model, y, grids, alpha, batch, size)
        if device.type == "cuda":
            torch.cuda.synchronize()
        times.append(time.perf_counter() - t0)
    return statistics.median(times)


def parse_grid(text: str):
    pairs = []
    for item in text.split(","):
        item = item.strip().lower()
        if not item:
            continue
        if "x" not in item:
            raise SystemExit(f"配置 {item} 应写成 步数x副本数，例如 10x30")
        t, n = item.split("x", 1)
        pairs.append((int(t), int(n)))
    if not pairs:
        raise SystemExit("--grid 为空")
    return pairs


def main() -> int:
    parser = argparse.ArgumentParser(description="标定攻击吞吐，供 BP 换算墙钟")
    parser.add_argument("--device", default=None, help="cuda / cpu，默认自动选")
    parser.add_argument("--model", default="resnet50")
    parser.add_argument("--batch", type=int, default=25)
    parser.add_argument("--size", type=int, default=224)
    parser.add_argument("--grid", default="10x1,10x30,30x10,100x3,300x1",
                        help="逗号分隔的 步数x副本数，默认含标准实验与 H-0002 四格")
    parser.add_argument("--eps", type=float, default=16 / 255)
    parser.add_argument("--repeats", type=int, default=2)
    parser.add_argument("--warmup", type=int, default=1)
    # Jupyter / Colab 启动脚本时会注入 -f kernel-xxx.json，parse_args 会把它当非法参数退出。
    # 用 parse_known_args 吃掉这些，notebook 里直接 %run 也能跑。
    args, unknown = parser.parse_known_args()
    if unknown:
        print(f"忽略内核注入的参数：{' '.join(unknown)}\n")

    if args.device:
        device = torch.device(args.device)
    else:
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    if device.type == "cpu":
        print("警告：在 CPU 上标定。这些数对 GPU 无参考价值，只用于验证脚本本身。\n")

    model = build_model(args.model, device)
    gpu_name = torch.cuda.get_device_name(0) if device.type == "cuda" else "cpu"
    print(f"设备：{gpu_name}")
    print(f"模型：{args.model}，batch={args.batch}，输入 {args.size}×{args.size}")
    print(f"torch {torch.__version__}，每组 {args.repeats} 次取中位数\n")

    print("| T | N | BP/图 | 每图秒 | BP/秒 | 图/秒（整条攻击） | 1000 图 |")
    print("|---|---|---|---|---|---|---|")

    rows = []
    for steps, copies in parse_grid(args.grid):
        alpha = args.eps / max(steps, 1)
        elapsed = measure(model, device, args.batch, args.size, steps, copies,
                          alpha, args.repeats, args.warmup)
        per_image = elapsed / args.batch
        bp_per_image = steps * copies
        bp_per_s = args.batch * bp_per_image / elapsed
        img_per_s = args.batch / elapsed
        thousand = 1000 / img_per_s
        rows.append((steps, copies, bp_per_image, per_image, bp_per_s, img_per_s, thousand))
        human = f"{thousand/60:.1f} 分钟" if thousand < 3600 else f"{thousand/3600:.1f} 小时"
        print(
            f"| {steps} | {copies} | {bp_per_image} | {per_image:.3f} | "
            f"{bp_per_s:,.0f} | {img_per_s:.2f} | {human} |"
        )

    print("\n把这些数记进实验记录，带上硬件名、batch 与日期。换环境重标，旧值不覆盖。")
    print("换算：墙钟 = 图数 ÷ 图/秒（整条攻击那一列，不是 BP/秒）。")
    return 0


if __name__ == "__main__":
    # 不要在成功时 raise SystemExit(0)：Colab/Jupyter 会把任何 SystemExit 渲染成红色
    # 「An exception has occurred」，哪怕退出码是 0。只有失败才抛。
    _code = main()
    if _code:
        raise SystemExit(_code)
