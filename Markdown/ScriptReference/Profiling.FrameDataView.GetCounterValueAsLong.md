---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.GetCounterValueAsLong.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.GetCounterValueAsLong.html"
source_sha256: 75fff8f34a6e5addbbcf10ca9fabe71c72df27cff07de48e1e660f3be8c89904
---

# [FrameDataView](Profiling.FrameDataView.md).GetCounterValueAsLong

## Declaration

```csharp
public long GetCounterValueAsLong(int markerId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| markerId | Marker identifier. |

### Returns

**long**
Returns the counter value as *long*.

### Description

Gets the last value of a counter marker in the frame as a long data type.

Use to retrieve the last data sample of a marker with [MarkerFlags.Counter](Unity.Profiling.LowLevel.MarkerFlags.Counter.md) flag.

```csharp
using UnityEditor.Profiling;

class Example
{
    static unsafe long ExtractMyCounterValue(FrameDataView frameData, string counterName)
    {
        var counterMarkerId = frameData.GetMarkerId(counterName);
        return frameData.GetCounterValueAsLong(counterMarkerId);
    }
}
```

**Note:**
  
If no data was produced for the counter in the frame, the return value is 0.  
  
Additional resources: [HasCounterValue](Profiling.FrameDataView.HasCounterValue.md), [GetCounterValuePtr](Profiling.FrameDataView.GetCounterValuePtr.md).
