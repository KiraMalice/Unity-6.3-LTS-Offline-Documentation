---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.DistanceMetric.CustomAxis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.DistanceMetric.CustomAxis.html"
source_sha256: 5202deb17b830c408337c1948d9fc24fdba72a712fac6ee85beb41e54f12a1f3
---

# [DistanceMetric](Rendering.DistanceMetric.md).CustomAxis

## Declaration

```csharp

```

### Description

Sort objects based on distance along a custom axis.

Objects are sorted based on distance along a custom axis. For example, you could specify this mode and the axis to be (0.0f, 1.0f, 0.0f). This will effectively make renderers sorted to the back as they go up in Y. This is a common feature of 2.5D games.  
  
Note: This has a lower priority compared to other sorting criterias such as [SortingLayer](SortingLayer.md).
