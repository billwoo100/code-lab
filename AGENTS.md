# code-lab · 项目规矩（AGENTS.md）

视频 KJybu1Y2tyY 第 1 步「环境搭建」要求写进项目根目录的两条硬规矩：

1. **每次改动后立刻 `git commit`** —— 不许攒着不提交。
2. **每次改动必须写或更新测试，交付前测试全部通过** —— 测试没过不算做完。

## 本项目怎么跑测试
```bash
python3 -m unittest discover -s tests -v
```

## 目录
- `src/` 放代码
- `tests/` 放单元测试
