---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.GetCounterValuePtr.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.GetCounterValuePtr.html"
source_sha256: 830c9a03aab6fe3415483845ea3e9336ac3b8cf2b33fcfb7ab2bcc1e31330cbb
---

# [FrameDataView](Profiling.FrameDataView.md).GetCounterValuePtr

## Declaration

```csharp
public void* GetCounterValuePtr(int markerId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| markerId | Marker identifier. |

### Returns

**void\***
Returns unsafe pointer to the counter value.

### Description

Gets unsafe pointer to the last value of a counter marker in the frame.

Use to retrieve a pointer to the last data sample of a marker with [MarkerFlags.Counter](Unity.Profiling.LowLevel.MarkerFlags.Counter.md) flag.

```csharp
using UnityEditor.Profiling;

class Example
{
    static unsafe bool TryExtractMyCounterValue(FrameDataView frameData, string counterName, out int counterValue)
    {
        var counterMarkerId = frameData.GetMarkerId(counterName);
        void* valuePtr = frameData.GetCounterValuePtr(counterMarkerId);
        if (valuePtr == null)
        {
            counterValue = 0;
            return false;
        }

        counterValue = *(int*)valuePtr;
        return true;
    }
}
```

**Note:**
  
If no data was produced for the counter in the frame, the return value is null.
