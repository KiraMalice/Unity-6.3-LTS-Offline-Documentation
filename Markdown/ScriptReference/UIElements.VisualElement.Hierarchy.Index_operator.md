---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.Hierarchy.Index_operator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.Hierarchy.Index_operator.html"
source_sha256: 2dabbd9da15a162e4de855328e2bfbdb76471157e2c74068514b95347f1d6f73
---

# [VisualElement.Hierarchy](UIElements.VisualElement.Hierarchy.md).this[int]

## Declaration

```csharp
public UIElements.VisualElement this[int];
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | The index of the child |

### Returns

**VisualElement**
The [VisualElement](UIElements.VisualElement.md) at this index

### Description

Returns the element at the specified index in the hierarchy

Throws an IndexOutOfRangeException exception if the index is invalid.
