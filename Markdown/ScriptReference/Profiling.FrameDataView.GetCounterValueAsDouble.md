---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.GetCounterValueAsDouble.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.GetCounterValueAsDouble.html"
source_sha256: 4116cbb4027fc567922681a790cc5128cda17d9579fd5877d97df96423226ede
---

# [FrameDataView](Profiling.FrameDataView.md).GetCounterValueAsDouble

## Declaration

```csharp
public double GetCounterValueAsDouble(int markerId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| markerId | Marker identifier. |

### Returns

**double**
Returns the counter value as *double*.

### Description

Gets the last value of a counter marker in the frame as a double data type'.

Use to retrieve the last data sample of a marker with [MarkerFlags.Counter](Unity.Profiling.LowLevel.MarkerFlags.Counter.md) flag.

```csharp
using UnityEditor.Profiling;

class Example
{
    static unsafe double ExtractMyCounterValue(FrameDataView frameData, string counterName)
    {
        var counterMarkerId = frameData.GetMarkerId(counterName);
        return frameData.GetCounterValueAsDouble(counterMarkerId);
    }
}
```

**Note:**
  
If no data was produced for the counter in the frame, the return value is 0.  
  
Additional resources: [HasCounterValue](Profiling.FrameDataView.HasCounterValue.md), [GetCounterValuePtr](Profiling.FrameDataView.GetCounterValuePtr.md).
