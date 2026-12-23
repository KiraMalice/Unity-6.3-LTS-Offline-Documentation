---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlColorAttributeDescription.GetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlColorAttributeDescription.GetValueFromBag.html"
source_sha256: cbf57d2b4b973e5517c31bee9b1fdc53cc1ad85f27a2f09305fb3b9d5679a6d9
---

# [UxmlColorAttributeDescription](UIElements.UxmlColorAttributeDescription.md).GetValueFromBag

## Declaration

```csharp
public Color GetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | The bag of attributes. |
| cc | The context in which the values are retrieved. |

### Returns

**Color**
The value of the attribute.

### Description

Retrieves the value of this attribute from the attribute bag. Returns the value if found; otherwise, it returns defaultValue.
