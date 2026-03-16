# pyvoicebox

`pyvoicebox` 将原始的 VOICEBOX MATLAB `.m` 函数封装为可在 Python 中调用的模块。

## 工作原理

- 每一个 VOICEBOX 函数都会以相同名称的 Python 函数形式暴露出来。
- 函数调用通过 `oct2py` 在 GNU Octave 中执行。
- 原始的 MATLAB 文件包含在 `pyvoicebox/matlab_src` 目录中。

## 安装

```bash
pip install -r requirements.txt
# 另外需要在系统中安装 GNU Octave
````

## 使用方法

```python
from pyvoicebox import frq2mel
y = frq2mel(1000)
```

大多数封装函数都支持 `nout` 参数，用于控制 MATLAB 返回值的数量：

```python
from pyvoicebox import frq2erb
erb, bnd = frq2erb(1000, nout=2)
```
