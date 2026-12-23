---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlIntAttributeDescription.GetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlIntAttributeDescription.GetValueFromBag.html"
source_sha256: 3b1800c77bdc314eb1a3cedf68b439689537ff7db3f235133277f6c04a27cc0c
---

# [UxmlIntAttributeDescription](UIElements.UxmlIntAttributeDescription.md).GetValueFromBag

## Declaration

```csharp
public int GetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | The bag of attributes. |
| cc | The context in which the values are retrieved. |

### Returns

**int**
The value of the attribute.

### Description

Retrieves the value of this attribute from the attribute bag. Returns the value if found; otherwise, it returns defaultValue.
