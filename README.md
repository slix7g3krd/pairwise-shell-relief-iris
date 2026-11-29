# pairwise-shell-relief-iris

## 领域

游戏、图形与多媒体

## 主题

贝雕虹彩采集与壳厚场剖面

## 说明

虹彩按多角度偏振采集、曲面按壳厚场反投影、焦栈按局部清晰度融合。

初始状态下 `imaging/shellcarve.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
