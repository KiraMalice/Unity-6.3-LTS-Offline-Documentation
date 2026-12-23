---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlHash128AttributeDescription.GetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlHash128AttributeDescription.GetValueFromBag.html"
source_sha256: d24b5e7bea0b242f5e3da46c45bd1181c8174a722e2a3b53a9a17c7ff88e00fb
---

# [UxmlHash128AttributeDescription](UIElements.UxmlHash128AttributeDescription.md).GetValueFromBag

## Declaration

```csharp
public Hash128 GetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | The bag of attributes. |
| cc | The context in which the values are retrieved. |

### Returns

**Hash128**
The value of the attribute.

### Description

Retrieves the value of this attribute from the attribute bag. Returns the value if found; otherwise, it returns defaultValue.
