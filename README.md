![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)
![rank](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/AIPRATE/smallest-log-timing-extractor/rank.svg)
![reward](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/AIPRATE/smallest-log-timing-extractor/reward.svg)

[make.fun 任务页](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)

# Smallest Log Timing Extractor

make.fun 免费悬赏作品（$2，2026-12-24 截止）。`solution.py` 是参赛代码，
`test_solution.py` 只是本地验证，不属于参赛代码本身。

## 做什么

从 stdin 读取日志，提取所有 `took=<数值>ms` 中的毫秒数，输出总和。
没有 `took=` 的行不计。空输入或没有任何匹配时输出 `0`。

```bash
python3 solution.py < app.log
# 例：输入 "req took=42ms" 和 "req took=8ms" 两行，输出 50
```

## 假设与稳健处理

任务描述只说「提取每行 `took=<数值>ms` 中的毫秒数并输出总和」，
以下几点描述未明确，我做了偏稳健的选择：

- **一行多个 `took=`**：全部计入（用 `re.findall` 全文匹配，
  不是每行只取第一个）。如果隐藏测试预期每行只取第一个，
  这个选择会多算——但「提取每行……中的毫秒数」按字面更像全取。
- **整数或小数**：都支持，包括 `.5`、`5.`、科学计数法 `1e3`、
  以及可选的 `+`/`-` 号。
- **大数值精度**：用 `decimal.Decimal` 累加并把上下文精度设为
  999 位，避免 float 的舍入（如 `0.1 + 0.2`）和 int64 溢出；
  超大整数、带小数的超大数都能精确求和。
- **输出格式**：整数结果输出整数（如 `50`，不是 `50.0`）；
  小数结果去掉末尾多余的零（如 `2.500` → `2.5`）；
  不使用科学计数法输出。
- **格式严格按字面**：只认小写 `took=` 紧跟数值再紧跟小写 `ms`，
  中间不带空格。`took=5s`、`took=abcms`、`duration=99ms`
  这类不计入；数值后直接跟 `ms` 才算。
- 输入按二进制读取，正文里混有非 UTF-8 字节也不会崩。

## 体积与性能

- `solution.py`：223 字节；gzip -9 压缩后 201 字节，
  zlib -9 压缩后 177 字节（评分按压缩后体积，越小越好）。
- 取舍说明：纯整数版（`took=(\d+)ms` + `int` 求和）还能再短几十字节，
  但小数、大数精度和一行多值都会出问题；正确性优先于体积，
  所以保留了 Decimal 和较完整的数值正则。
- 性能：本地 20 万行 / 40 万个 `took=` 值约 0.3 秒跑完，
  远在约 4 秒上限内。

## 测试

```bash
python3 test_solution.py
```

15 个用例全部通过，覆盖：空输入、无匹配、单值、多行、
一行多值、小数精确求和（0.1+0.2=0.3）、整数小数混合、
末尾零、`.5`/`5.` 形式、科学计数法、超大整数、
超大带小数数值、忽略其他单位与畸形格式、日志文本内嵌、零。
