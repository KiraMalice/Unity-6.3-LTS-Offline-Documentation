---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlDoubleAttributeDescription.GetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlDoubleAttributeDescription.GetValueFromBag.html"
source_sha256: 64996d086ff75b98466fa3ba90b82986152db449ba92dbf6f2515cd0017eaa3d
---

# [UxmlDoubleAttributeDescription](UIElements.UxmlDoubleAttributeDescription.md).GetValueFromBag

## Declaration

```csharp
public double GetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | The bag of attributes. |
| cc | The context in which the values are retrieved. |

### Returns

**double**
The value of the attribute.

### Description

Retrieves the value of this attribute from the attribute bag. Returns the value if found; otherwise, it returns defaultValue.
