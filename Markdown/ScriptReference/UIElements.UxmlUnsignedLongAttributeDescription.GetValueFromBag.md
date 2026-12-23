---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlUnsignedLongAttributeDescription.GetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlUnsignedLongAttributeDescription.GetValueFromBag.html"
source_sha256: 40205254b8d0b1ef53835125807fc9e4e9ac8d2562a7d30cc785af5662d44210
---

# [UxmlUnsignedLongAttributeDescription](UIElements.UxmlUnsignedLongAttributeDescription.md).GetValueFromBag

## Declaration

```csharp
public ulong GetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | The bag of attributes. |
| cc | The context in which the values are retrieved. |

### Returns

**ulong**
The value of the attribute.

### Description

Retrieves the value of this attribute from the attribute bag. Returns the value if found; otherwise, it returns defaultValue.
