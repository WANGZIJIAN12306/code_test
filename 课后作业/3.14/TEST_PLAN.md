# Checkout 微服务测试计划

### 1. 测试目标与范围
* **目标**: 验证 /checkout 接口功能的正确性、异常处理和健壮性。
* [cite_start]**测试范围**: /checkout (POST) 接口 [cite: 136]。
* **排除范围**: 前端 UI、Flask 框架性能。

### 2. 测试策略
* **方法**: API 自动化测试。
* [cite_start]**工具**: `pytest` [cite: 136][cite_start], `requests` [cite: 136][cite_start], `pytest-html` [cite: 137]。

### 3. 测试用例设计 (覆盖率)
[cite_start]根据服务代码 [cite: 136] 分析：

| 场景               | 输入 (JSON)                                                  | 预期 Status Code | 预期响应                  |
| :----------------- | :----------------------------------------------------------- | :--------------- | :------------------------ |
| **正常-单商品**    | `{"items": [{"price": 20, "quantity": 3}]}`                  | 200              | `{"total": 60}`           |
| **正常-多商品**    | `{"items": [{"price": 10, "quantity": 2}, {"price": 5, "quantity": 1}]}` | 200              | `{"total": 25}`           |
| **异常-空购物车**  | `{"items": []}`                                              | 400              | `{"error": "empty cart"}` |
| **异常-无items键** | `{}`                                                         | 400              | `{"error": "empty cart"}` |

### 4. 风险分析 (安全考虑)
* [cite_start]**风险**: 当 `price` 或 `quantity` 为非数字（如字符串）时，`sum()` 函数 [cite: 136] 将引发 `TypeError`，导致服务器返回 500 崩溃。
* **测试用例**: `{"items": [{"price": "ten", "quantity": 1}]}`，预期 Status Code 500。