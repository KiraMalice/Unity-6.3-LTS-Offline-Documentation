---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.GraphView.CalculateFrameTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.GraphView.CalculateFrameTransform.html"
source_sha256: 1677fac6023f40852e42018050fbc6fae2acd29c50d7cf101c737ad6439447c3
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphView](Experimental.GraphView.GraphView.md).CalculateFrameTransform

## Declaration

```csharp
public static void CalculateFrameTransform(Rect rectToFit,
Rect clientRect,
int border,
out Vector3 frameTranslation,
out Vector3 frameScaling);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rectToFit | Rectangle to fit. |
| clientRect | Parent rectangle. |
| border | Border size. |
| frameTranslation | Calculated translation. |
| frameScaling | Calculated scaling. |

### Description

Calculate the view transform based on zoom level and the size of the window or parent.
