---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectTransform.SetInsetAndSizeFromParentEdge.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectTransform.SetInsetAndSizeFromParentEdge.html"
source_sha256: d698010f0f90be5802bdb1a271c32f819712c030c9665e3dfd8efad58e80b0d5
---

# [RectTransform](RectTransform.md).SetInsetAndSizeFromParentEdge

## Declaration

```csharp
public void SetInsetAndSizeFromParentEdge(RectTransform.Edge edge,
float inset,
float size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| edge | The edge of the parent rectangle to inset from. |
| inset | The inset distance. |
| size | The size of the rectangle along the same direction of the inset. |

### Description

Set the distance of this rectangle relative to a specified edge of the parent rectangle, while also setting its size.

Calling this method sets both the anchors, anchoredPosition, and sizeDelta, though only either the horizontal or vertical components, depending on which edge is specified for the inset.  
  
The method can particularly be useful when scripting layout behaviours, since it makes it simple to specify positions relative to the parent edges without needing to be concerned with anchoring functionality.
