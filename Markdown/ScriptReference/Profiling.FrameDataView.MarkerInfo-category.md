---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.MarkerInfo-category.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.MarkerInfo-category.html"
source_sha256: b67967393e73274b96ef2409be866982e2ec116eda70eafa1f7f4d3b3799b1c8
---

# [FrameDataView.MarkerInfo](Profiling.FrameDataView.MarkerInfo.md).category

## Declaration

```csharp
public ushort category;
```

### Description

Marker category.

Use to get the marker category.

```csharp
using System;
using System.Collections.Generic;
using UnityEditor.Profiling;
using Unity.Profiling.LowLevel;
using Unity.Profiling.LowLevel.Unsafe;

public class Example
{
    public static void GetAllRenderMarkers(FrameDataView frameData, List<int> renderMarkerIds)
    {
        renderMarkerIds.Clear();
        var markers = new List<FrameDataView.MarkerInfo>();
        frameData.GetMarkers(markers);
        foreach (var marker in markers)
        {
            if (marker.category == ProfilerUnsafeUtility.CategoryRender)
                renderMarkerIds.Add(marker.id);
        }
    }
}
```

Additional resources: [ProfilerUnsafeUtility](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.md).
