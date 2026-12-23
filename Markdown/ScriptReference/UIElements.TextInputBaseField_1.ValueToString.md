---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TextInputBaseField_1.ValueToString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TextInputBaseField_1.ValueToString.html"
source_sha256: a19c1a7a9bed48df8b763d9116faafd19113f8947588be95d680e2b33213887b
---

# [TextInputBaseField<T0>](UIElements.TextInputBaseField_1.md).ValueToString

## Declaration

```csharp
protected string ValueToString(TValueType value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The value to convert. |

### Returns

**string**
A string representing the value.

### Description

Converts a value of the specified generic type from the subclass to a string representation.

Subclasses must implement this method.
