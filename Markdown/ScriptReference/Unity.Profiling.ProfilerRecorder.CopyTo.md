---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerRecorder.CopyTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerRecorder.CopyTo.html"
source_sha256: e9aa8389d262892756f5335498ccca82fefcfa6cabc96f3662f55a0a7a235a41
---

# [ProfilerRecorder](Unity.Profiling.ProfilerRecorder.md).CopyTo

## Declaration

```csharp
public int CopyTo(ProfilerRecorderSample* dest,
int destSize,
bool reset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| dest | Pointer to the destination samples array. |
| destSize | Destination samples array size. |
| reset | Reset ProfilerRecorder. |

### Returns

**int**
Returns the count of the copied elements.

### Description

Copies collected samples to the destination array.

```csharp
using Unity.Profiling;

public class ExampleScript
{
    static double GetRecorderFrameAverage(ProfilerRecorder recorder)
    {
        var samplesCount = recorder.Capacity;
        if (samplesCount == 0)
            return 0;

        double r = 0;
        unsafe
        {
            var samples = stackalloc ProfilerRecorderSample[samplesCount];
            recorder.CopyTo(samples, samplesCount);
            for (var i = 0; i < samplesCount; ++i)
                r += samples[i].Value;
            r /= samplesCount;
        }

        return r;
    }
}
```

---

## Declaration

```csharp
public void CopyTo(List<ProfilerRecorderSample> outSamples,
bool reset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| outSamples | Destination list. |
| reset | Reset ProfilerRecorder. |

### Description

Copies all collected samples to the destination list.
