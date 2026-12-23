---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.GetItemMarkerFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.GetItemMarkerFlags.html"
source_sha256: 49e50c6595ad690053b302971551b719c3e04d813b4450b54662c8a696f0ab75
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).GetItemMarkerFlags

## Declaration

```csharp
public Unity.Profiling.LowLevel.MarkerFlags GetItemMarkerFlags(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Hierarchy item identifier. |

### Returns

**MarkerFlags**
Marker usage flags.

### Description

Use to retrieve a marker usage flags.

Marker usage flags give insight into sample origin (scripting or native code).  
  
Additional resources: [HierarchyFrameDataView.GetItemMarkerID](Profiling.HierarchyFrameDataView.GetItemMarkerID.md).
