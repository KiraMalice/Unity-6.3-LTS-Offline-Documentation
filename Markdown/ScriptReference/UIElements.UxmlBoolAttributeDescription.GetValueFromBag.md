---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlBoolAttributeDescription.GetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlBoolAttributeDescription.GetValueFromBag.html"
source_sha256: 1bc3dc54710036379606432b8c2e159faaca6e81aafeb874cc212e776c0d1137
---

# [UxmlBoolAttributeDescription](UIElements.UxmlBoolAttributeDescription.md).GetValueFromBag

## Declaration

```csharp
public bool GetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | The bag of attributes. |
| cc | The context in which the values are retrieved. |

### Returns

**bool**
The value of the attribute.

### Description

Retrieves the value of this attribute from the attribute bag. Returns the value if found; otherwise, it returns defaultValue.
