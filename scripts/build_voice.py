#!/usr/bin/env python3
"""Generate 18 compact Mandarin voiceover clips (6 KPs x 3 scenes) using macOS Tingting."""
import base64
import json
import os
import subprocess

ROOT = "/Users/hupeng/.gemini/antigravity/scratch/math-unit6-demo"
OUT_DIR = os.path.join(ROOT, "build_voice")
os.makedirs(OUT_DIR, exist_ok=True)

SCRIPTS = {
    "kp1_s1": "怎么算平行四边形的面积呢？看动画！沿着高把左边的直角三角形剪下来，平移到右边，它就变成了一个长方形！长方形的长就是底，宽就是高。",
    "kp1_s2": "所以平行四边形的面积公式特别简单：面积等于底乘高。记住哦，平行四边形不需要除以二！",
    "kp1_s3": "考试最爱挖两个坑：第一，高必须和底垂直，认准直角符号，千万别用底乘斜边！第二，把长方形木框拉歪时，周长不变，高变矮了，所以面积变小。",

    "kp2_s1": "三角形的面积怎么来的？看动画！把一个三角形复制一份，旋转一百八十度拼在一起，正好拼成一个平行四边形！",
    "kp2_s2": "一个三角形正好占平行四边形的一半，所以面积等于底乘高，再除以二。如果是直角三角形，两条直角边互为底和高，别拿最长的斜边来乘！",
    "kp2_s3": "五年级丢分王来了！如果题目告诉你面积和底，让你反求高，第一步一定要先把面积乘二，还原成平行四边形，再除以底！千万别直接拿面积除以底哦。",

    "kp3_s1": "梯形面积也有拼接魔法！看动画，把两个完全一样的梯形一正一反倒扣拼在一起，就变成了一个大平行四边形，它的底正好是上底加下底！",
    "kp3_s2": "所以梯形面积等于括号上底加下底，乘高，再除以二。记住一定要先把上底和下底加起来，最后别忘除以二！",
    "kp3_s3": "遇到靠墙围梯形菜地的篱笆题，不用分别算上底和下底！因为靠墙那面不围篱笆，直接用篱笆总长减去高，得到的就是上底加下底，直接代入公式秒出答案！",

    "kp4_s1": "两条平行线之间的距离处处相等。看动画，不管三角形的顶点在上面怎么左右滑动，它的底没变，高也没变，所以面积始终一模一样！",
    "kp4_s2": "记住两条黄金结论：第一，等底等高的三角形面积相等；第二，三角形面积，等于和它等底等高的平行四边形面积的一半。",
    "kp4_s3": "判断题专防两大陷阱：说三角形面积是平行四边形一半，漏掉等底等高就是错的！说两个面积相等的三角形一定能拼成平行四边形，也是错的，必须形状大小完全一样才行！",

    "kp5_s1": "遇到房子形、L形这种没学过的组合图形怎么办？第一招叫分割法：画一条虚线，把它切成学过的长方形和三角形，分别算完再相加！",
    "kp5_s2": "第二招叫添补法：如果图形缺了一角，先把它补成一个完整的大长方形，算出大面积，再减去补上的空白小块，往往算得更快！",
    "kp5_s3": "做组合图形最容易犯两个错：一是切完后忘了用总长减已知段来找隐含边长，二是拆出的三角形最后又忘了除以二，写完记得复查一遍哦！",

    "kp6_s1": "做面积题第一眼别急着算，先扫一眼单位！如果底是两米，高是五十厘米，单位不统一，直接相乘就掉坑啦！",
    "kp6_s2": "先把单位统一成和问题一样的，比如五十厘米等于零点五米，再算二乘零点五等于一平方米。记住一米等于十分米，等于一百厘米！",
    "kp6_s3": "遇到数方格估算树叶这种不规则图形，口诀很简单：先数出完整的满格，再把所有不满一格的统统按半格算，也就是数量除以二，最后两者相加！",
}

b64_map = {}
total_bytes = 0
for key, text in SCRIPTS.items():
    wav_p = os.path.join(OUT_DIR, f"{key}.wav")
    m4a_p = os.path.join(OUT_DIR, f"{key}.m4a")
    subprocess.run(["say", "-v", "Tingting", "-r", "195", "-o", wav_p, "--data-format=LEI16@22050", text], check=True)
    subprocess.run(["afconvert", "-f", "m4af", "-d", "aac", "-b", "24000", wav_p, m4a_p], check=True)
    os.remove(wav_p)
    raw = open(m4a_p, "rb").read()
    total_bytes += len(raw)
    b64_map[key] = base64.b64encode(raw).decode("ascii")

out_json = os.path.join(OUT_DIR, "voices_b64.json")
with open(out_json, "w", encoding="utf-8") as f:
    json.dump(b64_map, f)
print(f"Generated {len(b64_map)} clips, raw m4a total = {total_bytes/1024:.1f} KB, b64 json = {os.path.getsize(out_json)/1024:.1f} KB")
