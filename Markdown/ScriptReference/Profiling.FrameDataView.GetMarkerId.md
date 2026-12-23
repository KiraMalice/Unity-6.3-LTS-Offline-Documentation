---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.GetMarkerId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.GetMarkerId.html"
source_sha256: 082dc336bcecf4b0211f97130ce5fe0cef398e48b0f60ec4d7e267ca7831d5e5
---

# [FrameDataView](Profiling.FrameDataView.md).GetMarkerId

## Declaration

```csharp
public int GetMarkerId(string markerName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| markerName | Marker name. |

### Returns

**int**
Returns marker identifier as integer. Returns *invalidMarkerId* if there is no such marker in the capture.

### Description

Get Profiler marker identifier for a specific name.

Use marker identifier to avoid string allocations when traversing Profiler data.  
  
The Profiler uses a unique identifier for each marker it creates during a profiling session. The markers can generate many samples which [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md) and [RawFrameDataView](Profiling.RawFrameDataView.md) can access.  
All samples that the same marker generates have the same integer marker identifier and the same name.  
  
Marker identifiers are persistent for the entire profiling session.

```csharp
using System;
using Unity.Collections;
using UnityEditor.Profiling;
using UnityEditorInternal;
using UnityEngine;
using UnityEngine.Profiling;

public class Example
{
    public static long GetGCAllocs(int frameIndex)
    {
        long totalGcAllocSize = 0;

        int gcAllocMarkerId = FrameDataView.invalidMarkerId;

        for (int threadIndex = 0;; ++threadIndex)
        {
            using (RawFrameDataView frameData = ProfilerDriver.GetRawFrameDataView(frameIndex, threadIndex))
            {
                if (!frameData.valid)
                    break;

                if (gcAllocMarkerId == FrameDataView.invalidMarkerId)
                {
                    gcAllocMarkerId = frameData.GetMarkerId("GC.Alloc");
                    if (gcAllocMarkerId == FrameDataView.invalidMarkerId)
                        break;
                }

                int sampleCount = frameData.sampleCount;
                for (int i = 0; i < sampleCount; ++i)
                {
                    if (gcAllocMarkerId != frameData.GetSampleMarkerId(i))
                        continue;

                    long gcAllocSize = frameData.GetSampleMetadataAsLong(i, 0);
                    totalGcAllocSize += gcAllocSize;
                }
            }
        }

        return totalGcAllocSize;
    }
}
```

Additional resources: [GetMarkerName](Profiling.FrameDataView.GetMarkerName.md), [HierarchyFrameDataView.GetItemMarkerID](Profiling.HierarchyFrameDataView.GetItemMarkerID.md), [RawFrameDataView.GetSampleMarkerId](Profiling.RawFrameDataView.GetSampleMarkerId.md).
