#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""渲染 AI 日报 2026-12-07 短视频画面帧（1080x1920）"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
FONT_B = "/System/Library/Fonts/Hiragino Sans GB.ttc"   # index 2 = W6
FONT_R = "/System/Library/Fonts/Hiragino Sans GB.ttc"   # index 0 = W3
CYAN = (79, 227, 193)
BLUE = (90, 200, 255)
WHITE = (247, 250, 252)
GREY = (150, 168, 182)


def fb(s):
    return ImageFont.truetype(FONT_B, s, index=2)


def fr(s):
    return ImageFont.truetype(FONT_R, s, index=0)


def base(bg_path):
    bg = Image.open(bg_path).convert("RGB").resize((W, H), Image.LANCZOS)
    # 压暗 + 轻微模糊，保证文字可读
    bg = bg.filter(ImageFilter.GaussianBlur(1.2))
    dark = Image.new("RGB", (W, H), (4, 8, 14))
    bg = Image.blend(bg, dark, 0.45)
    # 左侧竖向深色渐变
    grad = Image.new("L", (W, 1))
    for x in range(W):
        grad.putpixel((x, 0), int(150 * max(0.0, 1 - (x - 40) / 900)))
    mask = grad.resize((W, H))
    shadow = Image.new("RGB", (W, H), (3, 6, 11))
    bg = Image.composite(shadow, bg, mask)
    return bg


def header(d, right_text, kicker="AI 日报"):
    d.text((84, 96), kicker, font=fb(40), fill=WHITE)
    d.text((84, 152), "第 85 期 · 2026.12.07", font=fr(28), fill=GREY)
    tw = d.textlength(right_text, font=fr(28))
    d.text((W - 84 - tw, 100), right_text, font=fr(28), fill=GREY)
    d.line([(84, 214), (W - 84, 214)], fill=(28, 52, 68), width=2)


def wrap(d, text, font, max_w):
    lines, cur = [], ""
    for ch in text:
        if ch == "\n":
            lines.append(cur)
            cur = ""
            continue
        if d.textlength(cur + ch, font=font) > max_w and cur:
            lines.append(cur)
            cur = ch
        else:
            cur += ch
    if cur:
        lines.append(cur)
    return lines


def story(bg_path, out, idx, kicker, headline, stats, footer):
    img = base(bg_path)
    d = ImageDraw.Draw(img)
    header(d, "2026.12.07")
    # 大号序号
    d.text((60, 250), idx, font=fb(300), fill=(18, 44, 60))
    # 分类
    d.text((90, 430), kicker, font=fr(32), fill=CYAN)
    # 主标题
    hf = fb(80)
    lines = wrap(d, headline, hf, W - 190)
    y = 500
    d.rectangle([(84, y + 8), (92, y + 8 + len(lines) * 112 - 24)], fill=CYAN)
    for ln in lines:
        d.text((118, y), ln, font=hf, fill=WHITE)
        y += 112
    # 数据块
    y = 1130 if len(lines) <= 2 else 1250
    for i, (val, label) in enumerate(stats):
        yy = y + i * 196
        d.text((84, yy), val, font=fb(76), fill=CYAN)
        d.text((84, yy + 92), label, font=fr(30), fill=GREY)
        if i < len(stats) - 1:
            d.line([(84, yy + 168), (W - 84, yy + 168)], fill=(24, 44, 58), width=1)
    # 页脚
    d.line([(84, H - 150), (W - 84, H - 150)], fill=(24, 44, 58), width=1)
    d.text((84, H - 126), footer, font=fr(26), fill=(120, 138, 152))
    img.save(out)


def cover(bg_path, out):
    img = base(bg_path)
    d = ImageDraw.Draw(img)
    header(d, "周一")
    d.text((84, 520), "AI 日报", font=fb(170), fill=WHITE)
    d.text((90, 730), "第 85 期", font=fb(64), fill=CYAN)
    d.text((90, 880), "2026 年 12 月 7 日", font=fr(40), fill=GREY)
    d.line([(90, 1010), (330, 1010)], fill=CYAN, width=4)
    t1 = "五条消息，一个共同问题"
    t2 = "决定权该放在哪一层"
    d.text((90, 1090), t1, font=fr(46), fill=(206, 220, 230))
    d.text((90, 1170), t2, font=fb(66), fill=WHITE)
    d.text((84, H - 126), "每天 18:40 更新 · 主条 5 + 速览 12", font=fr(26), fill=(120, 138, 152))
    img.save(out)


def ending(bg_path, out):
    img = base(bg_path)
    d = ImageDraw.Draw(img)
    header(d, "2026.12.07")
    d.text((84, 430), "五条线索", font=fr(36), fill=CYAN)
    lines = ["脚手架在变薄", "调度在变重", "入口在改写"]
    y = 540
    for ln in lines:
        d.text((84, y), ln, font=fb(96), fill=WHITE)
        y += 150
    d.line([(84, y + 40), (330, y + 40)], fill=CYAN, width=4)
    d.text((84, y + 110), "AI 日报 · 第 85 期", font=fr(40), fill=(206, 220, 230))
    d.text((84, H - 126), "明天见", font=fr(26), fill=(120, 138, 152))
    img.save(out)


if __name__ == "__main__":
    bg1 = os.path.join(HERE, "bg1.png")
    bg2 = os.path.join(HERE, "bg2.png")
    os.makedirs(os.path.join(HERE, "frames"), exist_ok=True)
    F = os.path.join(HERE, "frames")

    cover(bg1, os.path.join(F, "s0.png"))
    story(bg2, os.path.join(F, "s1.png"), "01", "AGENT 运行时 · 极简 harness",
          "脚手架砍到 202 个词\n强模型反而更能干",
          [("202", "词 · 系统提示全文，约 0.35K token"),
           ("+5.1 分", "11 组设置均值，作者自测"),
           ("-49%", "单任务成本 7.34 → 3.73 美元")],
          "微软研究院 FreeHand 0.1.3 · MIT · 无沙箱")
    story(bg1, os.path.join(F, "s2.png"), "02", "AI 编程 · 模型调度",
          "GitHub 靠调度器\n拿下编程智能体第一",
          [("60 分", "Coding Agent Index v2.1"),
           ("4.13 美元", "单任务 API 折算成本"),
           ("46 分", "仓库级任务，仅排第三")],
          "GitHub Copilot Fusion · 60 分只在 Max 档")
    story(bg2, os.path.join(F, "s3.png"), "03", "AI 编程 · 产品重构",
          "Le Chat 改名 Vibe\n聊天助手变编程代理",
          [("3 种形态", "work / code / chat 一个入口"),
           ("14.99 美元", "Pro 月费，Team 24.99 / 人"),
           ("0 个基准", "官方未给 SWE-bench 等数字")],
          "Mistral 官方产品页 · 原对话与订阅保留")
    story(bg1, os.path.join(F, "s4.png"), "04", "开发框架 · 智能体基础设施",
          "App Router 里\n直接写 Go",
          [("4.2×", "冷编译 183s → 44s"),
           ("-38%", "冷启峰值内存 24.1 → 15.0GB"),
           ("实验性", "仅 Turbopack，需 Go 1.24+")],
          "Vercel Next.js 16.5 · 性能数据为官方自测")
    story(bg2, os.path.join(F, "s5.png"), "05", "开源模型 · 可验证推理",
          "开源的不是分数\n是 416 条推理轨迹",
          [("416 条", "原始思维链，失败的也在"),
           ("65 / 140", "自建 HYM140 开放题解出"),
           ("26.4%", "Hy4 pass@1，厂商口径")],
          "腾讯混元 HyMath · Hy4 权重 + HyProver 代码")
    ending(bg1, os.path.join(F, "s6.png"))
    print("frames done")
