#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成旁白并合成 AI 日报 2026-12-07 竖屏短视频

旁白 TTS 默认走 CapCut 逆向接口（见 tts_capcut.py，仅供个人使用，接口可能失效）；
接口出问题时用 --tts say 退回 macOS 自带 say。
"""
import os, subprocess, json, sys, argparse

import tts_capcut

HERE = os.path.dirname(os.path.abspath(__file__))
FR = os.path.join(HERE, "frames")
AUD = os.path.join(HERE, "audio")
OUT = os.path.join(HERE, "segs")
for d in (AUD, OUT):
    os.makedirs(d, exist_ok=True)

ap = argparse.ArgumentParser(description="AI 日报竖屏视频合成")
ap.add_argument("--tts", choices=("capcut", "say"), default="capcut",
                help="旁白 TTS 引擎：capcut 走 CapCut 逆向接口（默认），say 退回 macOS 自带")
ap.add_argument("--voice", default=None,
                help="音色：capcut 填 CapCut 音色名（默认 zh_female_sistermango）；"
                     "say 填系统音色（默认 Tingting）")
args = ap.parse_args()
VOICE = args.voice or (tts_capcut.DEFAULT_VOICE if args.tts == "capcut" else "Tingting")

NAR = [
    "AI 日报第 85 期，2026 年 12 月 7 日。今天五条消息，都指向同一件事——决定权该放在哪一层。",
    "微软开源 FreeHand，把智能体脚手架砍到 202 个英文词，只留一个 bash、一份模型自己能改的记忆、一张每轮账单。11 组设置平均高 5.1 分、单任务成本低 49%；但换到中低档模型，分数反而掉 5 分以上。",
    "GitHub 靠 Copilot Fusion 拿下编程智能体榜第一，60 分。它不是新模型，是模型调度器：终端任务很强，仓库级任务只有 46 分；而且 60 分只在 Max 档，多数人的套餐开不了。",
    "Mistral 把聊天助手 Le Chat 整个改成编程代理，改名 Vibe：一个入口三种形态，Pro 每月 14.99 美元，但官方一个基准都没给。",
    "Next.js 16.5 让 App Router 直接写 Go：冷编译快 4.2 倍，内存降 38%，理由是智能体把服务器数量抬高了一个量级。目前是实验特性，只支持 Turbopack。",
    "腾讯开源 HyMath：Hy4 权重、416 条数学推理轨迹连失败的都放出来，自建 140 道开放题解出 65 道。分数不亮眼，但怎么错的更值钱。",
    "五条线索一句话——脚手架在变薄，调度在变重，入口在改写。明天见。",
]


def run(cmd):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode != 0:
        print("FAIL:", " ".join(cmd)[:300])
        print(p.stderr.decode("utf-8", "ignore")[-1500:])
        sys.exit(1)
    return p.stdout


def dur(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "default=nw=1:nk=1", path])
    return float(out.strip())


print(f"tts={args.tts} voice={VOICE}")
for i, text in enumerate(NAR):
    wav = os.path.join(AUD, f"n{i}.wav")
    if args.tts == "capcut":
        try:
            d = tts_capcut.synthesize(text, wav, voice=VOICE)
        except tts_capcut.CapCutTTSError as e:
            print("FAIL:", e)
            print("可改用 --tts say 退回 macOS 自带 TTS")
            sys.exit(1)
    else:
        aiff = os.path.join(AUD, f"n{i}.aiff")
        run(["say", "-v", VOICE, "-r", "185", "-o", aiff, text])
        run(["ffmpeg", "-y", "-i", aiff, "-ar", "44100", "-ac", "2", wav])
        d = dur(wav)
    print(i, "audio", round(d, 2), "s")

for i in range(len(NAR)):
    frame = os.path.join(FR, f"s{i}.png")
    wav = os.path.join(AUD, f"n{i}.wav")
    d = dur(wav) + 0.5
    fade_out = max(0.3, d - 0.35)
    vf = (
        "scale=1620:2880,"
        "zoompan=z='min(zoom+0.00035,1.06)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
        ":d=1:s=1080x1920:fps=30,"
        f"fade=t=in:st=0:d=0.35,fade=t=out:st={fade_out:.2f}:d=0.35,"
        "eq=contrast=1.02:saturation=1.02,format=yuv420p"
    )
    seg = os.path.join(OUT, f"seg{i}.mp4")
    run(["ffmpeg", "-y", "-loop", "1", "-framerate", "30", "-i", frame,
         "-i", wav, "-filter_complex", f"[0:v]{vf}[v]",
         "-map", "[v]", "-map", "1:a", "-t", f"{d:.2f}",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
         seg])
    print("seg", i, "ok", round(dur(seg), 2))

lst = os.path.join(OUT, "list.txt")
with open(lst, "w", encoding="utf-8") as f:
    for i in range(len(NAR)):
        f.write(f"file '{os.path.join(OUT, f'seg{i}.mp4')}'\n")

tmp = os.path.join(HERE, "_concat.mp4")
final = os.path.join(os.path.dirname(HERE), "AI日报-2026-12-07-竖屏.mp4")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst,
     "-c", "copy", "-movflags", "+faststart", tmp])
# 统一响度，便于手机外放
run(["ffmpeg", "-y", "-i", tmp, "-c:v", "copy",
     "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
     "-movflags", "+faststart", final])
print("final", final, round(dur(final), 2), "s")
