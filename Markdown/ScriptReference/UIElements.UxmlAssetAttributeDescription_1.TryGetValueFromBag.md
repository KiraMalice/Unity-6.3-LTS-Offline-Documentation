---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlAssetAttributeDescription_1.TryGetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlAssetAttributeDescription_1.TryGetValueFromBag.html"
source_sha256: 200c7f5281de49f568d0d45b725d3572d242408f4cc382f376f38c9f6214d607
---

# [UxmlAssetAttributeDescription<T0>](UIElements.UxmlAssetAttributeDescription_1.md).TryGetValueFromBag

## Declaration

```csharp
public bool TryGetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc,
out T value);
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
