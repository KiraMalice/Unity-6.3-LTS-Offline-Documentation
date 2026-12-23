---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlFloatAttributeDescription.GetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlFloatAttributeDescription.GetValueFromBag.html"
source_sha256: a013b10d05644e86342ef6e26f4d1fffd9cee7ff95a126d16112eab1c4ac93ff
---

# [UxmlFloatAttributeDescription](UIElements.UxmlFloatAttributeDescription.md).GetValueFromBag

## Declaration

```csharp
public float GetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | The bag of attributes. |
| cc | The context in which the values are retrieved. |

### Returns

**float**
The value of the attribute.

### Description

Retrieves the value of this attribute from the attribute bag. Returns the value if found; otherwise, it returns defaultValue.
