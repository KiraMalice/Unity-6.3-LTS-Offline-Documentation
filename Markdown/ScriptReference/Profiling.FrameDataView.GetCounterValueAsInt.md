---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.GetCounterValueAsInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.GetCounterValueAsInt.html"
source_sha256: 8595ea48850734aed2478ced3bfc7ca18b062c9478ee664e7cbe684d0acd31f6
---

# [FrameDataView](Profiling.FrameDataView.md).GetCounterValueAsInt

## Declaration

```csharp
public int GetCounterValueAsInt(int markerId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| markerId | Marker identifier. |

### Returns

**int**
Returns the counter value as *int*.

### Description

Gets the last value of a counter marker in the frame as an int data type'.

Use to retrieve the last data sample of a marker with [MarkerFlags.Counter](Unity.Profiling.LowLevel.MarkerFlags.Counter.md) flag.

```csharp
using UnityEditor.Profiling;

class Example
{
    static unsafe int ExtractMyCounterValue(FrameDataView frameData, string counterName)
    {
        var counterMarkerId = frameData.GetMarkerId(counterName);
        return frameData.GetCounterValueAsInt(counterMarkerId);
    }
}
```

**Note:**
  
If no data was produced for the counter in the frame, the return value is 0.  
  
Additional resources: [HasCounterValue](Profiling.FrameDataView.HasCounterValue.md), [GetCounterValuePtr](Profiling.FrameDataView.GetCounterValuePtr.md).
