---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlUnsignedIntAttributeDescription.GetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlUnsignedIntAttributeDescription.GetValueFromBag.html"
source_sha256: 31c723854a52582801174b80711c3f69b28f6a376f1f687e4dd5f13f3e9875ea
---

# [UxmlUnsignedIntAttributeDescription](UIElements.UxmlUnsignedIntAttributeDescription.md).GetValueFromBag

## Declaration

```csharp
public uint GetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | The bag of attributes. |
| cc | The context in which the values are retrieved. |

### Returns

**uint**
The value of the attribute.

### Description

Retrieves the value of this attribute from the attribute bag. Returns the value if found; otherwise, it returns defaultValue.
