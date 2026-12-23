---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlLongAttributeDescription.GetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlLongAttributeDescription.GetValueFromBag.html"
source_sha256: 40e74270d6be024d91cab8cb5203c5977b0659e3b76d60921e402d24ff90219a
---

# [UxmlLongAttributeDescription](UIElements.UxmlLongAttributeDescription.md).GetValueFromBag

## Declaration

```csharp
public long GetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | The bag of attributes. |
| cc | The context in which the values are retrieved. |

### Returns

**long**
The value of the attribute.

### Description

Retrieves the value of this attribute from the attribute bag. Returns the value if found; otherwise, it returns defaultValue.
