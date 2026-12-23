---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.GetMarkers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.GetMarkers.html"
source_sha256: a9d4c1bcae26dd5c7961ceb3260621a8d40af1f5e7cd5046d5254ce0554554de
---

# [FrameDataView](Profiling.FrameDataView.md).GetMarkers

## Declaration

```csharp
public void GetMarkers(List<MarkerInfo> markerInfoList);
```

### Parameters

| Parameter | Description |
| --- | --- |
| markerInfoList | List filled with marker descriptors. |

### Description

Gets all available markers for the current profiling session.

Use to retrieve all marker identifiers together with names and other information such as category, flags and metadata parameters.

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

Additional resources: [MarkerInfo](Profiling.FrameDataView.MarkerInfo.md).
