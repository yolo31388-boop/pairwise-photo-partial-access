# pairwise-photo-partial-access

## 领域

应用开发

## 主题

相册部分授权

## 说明

请求按最小、结果按集合、状态按实时。

## 目录

- `mobile/__init__.py`
- `mobile/photoaccess.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_photoaccess.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
