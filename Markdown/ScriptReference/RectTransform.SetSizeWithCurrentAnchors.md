---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectTransform.SetSizeWithCurrentAnchors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectTransform.SetSizeWithCurrentAnchors.html"
source_sha256: 53f7ee76c6cbebff80929b14093da8103c3031fdc26c3e771c242c8ea986ee3f
---

# [RectTransform](RectTransform.md).SetSizeWithCurrentAnchors

## Declaration

```csharp
public void SetSizeWithCurrentAnchors(RectTransform.Axis axis,
float size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| axis | The axis to specify the size along. |
| size | The desired size along the specified axis. |

### Description

Makes the RectTransform calculated rect be a given size on the specified axis.

This method produces the given size with the current anchoring. If the parent RectTransform changes size, the size of the rect may change. If the size is meant to stay, either the RectTransform anchors should be set not to stretch, or this method should be invoked again whenever the parent size changes.
