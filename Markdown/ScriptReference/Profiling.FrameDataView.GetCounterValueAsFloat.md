---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.GetCounterValueAsFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.GetCounterValueAsFloat.html"
source_sha256: f74a06233a3413c627cbf828246e3b9a6f29929022fe94cadb74a1c64f4ceb74
---

# [FrameDataView](Profiling.FrameDataView.md).GetCounterValueAsFloat

## Declaration

```csharp
public float GetCounterValueAsFloat(int markerId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| markerId | Marker identifier. |

### Returns

**float**
Returns the counter value as *float*.

### Description

Gets the last value of a counter marker in the frame as a float data type'.

Use to retrieve the last data sample of a marker with [MarkerFlags.Counter](Unity.Profiling.LowLevel.MarkerFlags.Counter.md) flag.

```csharp
using UnityEditor.Profiling;

class Example
{
    static unsafe float ExtractMyCounterValue(FrameDataView frameData, string counterName)
    {
        var counterMarkerId = frameData.GetMarkerId(counterName);
        return frameData.GetCounterValueAsFloat(counterMarkerId);
    }
}
```

**Note:**
  
If no data was produced for the counter in the frame, the return value is 0.  
  
Additional resources: [HasCounterValue](Profiling.FrameDataView.HasCounterValue.md), [GetCounterValuePtr](Profiling.FrameDataView.GetCounterValuePtr.md).
