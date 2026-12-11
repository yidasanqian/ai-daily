#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CapCut TTS 合成模块（逆向接口，仅供个人使用，接口可能随时失效）

⚠️ 这里调的是 CapCut 网页端 TTS 的**逆向接口**（第三方封装 capcut-tts-api），
   不是官方 API：不需要账号和 key（device_id 随机生成、签名公钥内置在包里），
   但接口地址、签名和音色列表都由 CapCut 单方面控制，随时可能被改动或封禁，
   失效时表现为请求报错、任务超时或返回空音频。仅供个人研究使用。

对外接口：
    synthesize(text, out_wav, voice=..., speed=...) -> float   返回音频时长（秒）

命令行：
    .venv/bin/python tts_capcut.py "文本" -o out.wav --voice zh_female_guaiqiaogirl
"""
import argparse
import os
import subprocess
import sys
import tempfile
import time

# 默认音色：日报里满是英文品牌名，实测同一段文案（Mistral / Le Chat / Vibe / FreeHand / bash），
# 語音助理把这些词念对了，而 guaiqiaogirl 念成 "Ms draw / Ali jet / 份"，xiaoyue 念成 "Lhat / YB"。
# 备选：zh_female_guaiqiaogirl（音色偏甜）、zh_female_xiaoyue；zh_female_naying 是明星音色，不可对外发布。
DEFAULT_VOICE = "zh_female_sistermango"

# 该 SDK 内部 SSML 把语速写死 rate="1.0"，没有暴露语速参数，只能用 ffmpeg atempo 后处理补偿。
# 实测同文本对比原 say -v Tingting -r 185 的音频时长：CapCut 原始语速是 say 的 1.24~1.27 倍长，
# 取 1.25 倍后与原来节奏基本一致（各段偏差 < 2%）。
DEFAULT_SPEED = 1.25

# 逆向接口不稳定：偶发 ret=3100 "task rate limit"（实测约 1/3 概率，与文本长短无关），
# 后端过载时还会直接断开连接（SSLEOFError）或返回 ret=1014 "system busy"。
# 退避重试通常能恢复，重试次数用尽才判定接口失效。
ATTEMPTS = 4
RETRY_BACKOFF = 5  # 秒，第 n 次失败后等 n * RETRY_BACKOFF


class CapCutTTSError(RuntimeError):
    """CapCut TTS 合成失败：接口失效、超时、返回空音频或 ffmpeg 转码失败"""


def _duration(path):
    """用 ffprobe 取媒体时长（秒）"""
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", path],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    if out.returncode != 0:
        raise CapCutTTSError("ffprobe 读不到时长：" + out.stderr.decode("utf-8", "ignore")[-500:])
    return float(out.stdout.strip())


def _to_wav(mp3, out_wav, speed):
    """mp3 转管线要求的 44100Hz 双声道 wav，顺带用 atempo 提速"""
    af = []
    if abs(speed - 1.0) > 1e-3:
        # atempo 单次只支持 0.5~2.0，1.25 在范围内
        af = ["-af", f"atempo={speed:g}"]
    cmd = ["ffmpeg", "-y", "-i", mp3] + af + [
        # 显式指定 wav 容器：调用方会先写 .part 再原子替换，扩展名不足以让 ffmpeg 推断格式
        "-ar", "44100", "-ac", "2", "-c:a", "pcm_s16le", "-f", "wav", out_wav,
    ]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode != 0:
        raise CapCutTTSError("ffmpeg 转 wav 失败：" + p.stderr.decode("utf-8", "ignore")[-800:])


def synthesize(text, out_wav, voice=DEFAULT_VOICE, speed=DEFAULT_SPEED, timeout=150):
    """合成一段旁白到 out_wav，返回时长（秒）；失败抛 CapCutTTSError，不会留下空音频"""
    text = (text or "").strip()
    if not text:
        raise CapCutTTSError("文本为空")
    try:
        from capcut_tts_api import CapCutClient
    except ImportError as e:
        raise CapCutTTSError(
            "未安装 capcut-tts-api，先执行：\n"
            "  python3 -m venv .venv\n"
            '  .venv/bin/pip install -i https://pypi.tuna.tsinghua.edu.cn/simple '
            'requests "git+https://github.com/K07VN/capcut-tts-api"'
        ) from e

    with tempfile.TemporaryDirectory(prefix="capcut-tts-") as tmp:
        mp3 = os.path.join(tmp, "tts.mp3")
        last_err = None
        for attempt in range(1, ATTEMPTS + 1):
            try:
                # 每次重试都新建 client（device_id 是进程级随机的，重建可顺带换掉连接池）
                client = CapCutClient(timeout=60)
                r = client.generate_speech(text, voice=voice, timeout=timeout)
                client.download_tts_audio(r, mp3)
                last_err = None
                break
            except Exception as e:  # SDK 自己的异常类层次较杂，统一收口成明确失败
                last_err = e
                if attempt < ATTEMPTS:
                    wait = attempt * RETRY_BACKOFF
                    print(f"  重试 {attempt}/{ATTEMPTS - 1}（{wait}s 后）：{e}", file=sys.stderr)
                    time.sleep(wait)
        if last_err is not None:
            raise CapCutTTSError(
                f"CapCut TTS 请求失败（逆向接口可能已失效，或音色 {voice} 不可用）：{last_err}"
            ) from last_err

        if not os.path.exists(mp3) or os.path.getsize(mp3) < 1024:
            raise CapCutTTSError(f"CapCut 返回的音频为空或过小：{mp3}")
        if _duration(mp3) < 0.3:
            raise CapCutTTSError("CapCut 返回的音频时长异常（<0.3s）")

        # 先写 .part 再原子替换：任何一步失败都不会在 out_wav 留下半截或空音频
        part = out_wav + ".part"
        try:
            _to_wav(mp3, part, speed)
            d = _duration(part)
            if d < 0.3:
                raise CapCutTTSError(f"转码后的 wav 时长异常：{d:.2f}s")
            os.replace(part, out_wav)
        except Exception:
            if os.path.exists(part):
                os.remove(part)
            raise

    return _duration(out_wav)


def main():
    ap = argparse.ArgumentParser(description="CapCut TTS 合成（逆向接口，仅供个人使用）")
    ap.add_argument("text", help="要合成的文本")
    ap.add_argument("-o", "--out", required=True, help="输出 wav 路径")
    ap.add_argument("--voice", default=DEFAULT_VOICE, help=f"音色，默认 {DEFAULT_VOICE}")
    ap.add_argument("--speed", type=float, default=DEFAULT_SPEED,
                    help=f"atempo 提速倍数，默认 {DEFAULT_SPEED}")
    ap.add_argument("--timeout", type=float, default=150, help="单段合成超时秒数，默认 150")
    args = ap.parse_args()
    try:
        d = synthesize(args.text, args.out, voice=args.voice,
                       speed=args.speed, timeout=args.timeout)
    except CapCutTTSError as e:
        print("FAIL:", e, file=sys.stderr)
        sys.exit(1)
    print(f"ok {args.out} {d:.2f}s voice={args.voice} speed={args.speed:g}")


if __name__ == "__main__":
    main()
