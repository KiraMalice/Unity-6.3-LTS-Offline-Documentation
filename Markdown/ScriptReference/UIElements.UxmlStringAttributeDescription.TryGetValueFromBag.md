---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlStringAttributeDescription.TryGetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlStringAttributeDescription.TryGetValueFromBag.html"
source_sha256: 3dd84755f73db69f3d616ac883b1f703cd1f2d90f12a44d7ba435491c8a61961
---

# [UxmlStringAttributeDescription](UIElements.UxmlStringAttributeDescription.md).TryGetValueFromBag

## Declaration

```csharp
public bool TryGetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc,
ref string value);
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
