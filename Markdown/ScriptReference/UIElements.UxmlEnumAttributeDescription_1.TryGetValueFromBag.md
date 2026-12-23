---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlEnumAttributeDescription_1.TryGetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlEnumAttributeDescription_1.TryGetValueFromBag.html"
source_sha256: ed322cfe3cd2066af35556ffa7cc8774113da06153f4fbd5a5c0b8e46ed6fe2b
---

# [UxmlEnumAttributeDescription<T0>](UIElements.UxmlEnumAttributeDescription_1.md).TryGetValueFromBag

## Declaration

```csharp
public bool TryGetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc,
ref T value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | The bag of attributes. |
| cc | The context in which the values are retrieved. |
| value | The value of the attribute. |

### Returns

**bool**
True if the value is found, false otherwise.

### Description

Attempts to retrieve the value of this attribute from the attribute bag and returns true if found, otherwise false.
