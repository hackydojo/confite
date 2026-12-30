# ![](https://i.ibb.co/JKWYP5X/Group-1.png)
### Easly manage configurations with tiny library

This a a work in progress. We will be updating it soon with more information and documentation on how to use and extend **Confite**

## Installing confite

```bash
pip install confite
```

## Adding settings at runtime

`add` accepts string values and updates only the current instance.
Adding an existing key replaces its local value without changing the
environment.

```python
from confite import Confite

config = Confite([])
config.add("PORT", "8080")
assert config.as_int("PORT") == 8080
```
