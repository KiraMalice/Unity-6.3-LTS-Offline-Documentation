---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.MarkerInfo-flags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.MarkerInfo-flags.html"
source_sha256: b8c8bb99106a57ea254731e18b5762d8c0006baf117e6bb93970c780ec998f41
---

# [FrameDataView.MarkerInfo](Profiling.FrameDataView.MarkerInfo.md).flags

## Declaration

```csharp
public Unity.Profiling.LowLevel.MarkerFlags flags;
```

### Description

Marker flags.

Use to determine marker origin and verbosity level.

```csharp
using System;
using System.Collections.Generic;
using UnityEditor.Profiling;
using Unity.Profiling.LowLevel;

public class Example
{
    public static void GetAllWarningMarkers(FrameDataView frameData, List<int> warningMarkerIds)
    {
        warningMarkerIds.Clear();
        var markers = new List<FrameDataView.MarkerInfo>();
        frameData.GetMarkers(markers);
        foreach (var marker in markers)
        {
            if (marker.flags.HasFlag(MarkerFlags.Warning))
                warningMarkerIds.Add(marker.id);
        }
    }
}
```

Additional resources: [MarkerFlags](Unity.Profiling.LowLevel.MarkerFlags.md).
