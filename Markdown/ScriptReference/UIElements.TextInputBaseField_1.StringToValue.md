---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TextInputBaseField_1.StringToValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TextInputBaseField_1.StringToValue.html"
source_sha256: 2871f3258c194808263200a975c8680a912289d7d68dcec733dfaafc5b5f769d
---

# [TextInputBaseField<T0>](UIElements.TextInputBaseField_1.md).StringToValue

## Declaration

```csharp
protected TValueType StringToValue(string str);
```

### Parameters

| Parameter | Description |
| --- | --- |
| str | The string to convert. |

### Returns

**TValueType**
A value converted from the string.

### Description

Converts a string to the value of the specified generic type from the subclass.

Subclasses must implement this method.
