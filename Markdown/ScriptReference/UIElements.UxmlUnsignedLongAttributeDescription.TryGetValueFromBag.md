---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlUnsignedLongAttributeDescription.TryGetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlUnsignedLongAttributeDescription.TryGetValueFromBag.html"
source_sha256: 2d5a7a899ea45f93187c2e7fac6f30c2dff29fa615611d8aa0931813f7951204
---

# [UxmlUnsignedLongAttributeDescription](UIElements.UxmlUnsignedLongAttributeDescription.md).TryGetValueFromBag

## Declaration

```csharp
public bool TryGetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc,
ref ulong value);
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
