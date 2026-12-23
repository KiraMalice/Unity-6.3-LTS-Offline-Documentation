---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlDoubleAttributeDescription.TryGetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlDoubleAttributeDescription.TryGetValueFromBag.html"
source_sha256: 3c5d61fb0532730c43d589b43c0fd014769d88edf28a42de34e211951fe99b90
---

# [UxmlDoubleAttributeDescription](UIElements.UxmlDoubleAttributeDescription.md).TryGetValueFromBag

## Declaration

```csharp
public bool TryGetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc,
ref double value);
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
