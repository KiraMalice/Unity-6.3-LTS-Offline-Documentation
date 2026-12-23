---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchExpression.GetBooleanValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchExpression.GetBooleanValue.html"
source_sha256: 0947a85ffadd3d7f86d59338abbc6443707be47f732a5697c4c41536a6cb2976
---

# [SearchExpression](Search.SearchExpression.md).GetBooleanValue

## Declaration

```csharp
public bool GetBooleanValue(bool defaultValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| defaultValue | Initial value if we cannot convert the innerText. |

### Returns

**bool**
Returns the boolean representation of the expression.

### Description

Try to parse the innerText and convert it to a boolean value.
