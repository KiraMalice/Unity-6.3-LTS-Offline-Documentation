---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerRecorderSample.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerRecorderSample.html"
source_sha256: be6312b8602310e17b0063ff8f05d8705d21ff63df499b51ba878876ec3f6de3
---

# ProfilerRecorderSample

struct in
Unity.Profiling

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

ProfilerRecorder sample data structure.

Use to get a value of the specific sample and count of subsamples for accumulated values.

```csharp
using Unity.Profiling;
using UnityEngine;

public class FrameTimeScript : MonoBehaviour
{
    ProfilerRecorder gcAllocCountPerFrameRecorder;

    void OnEnable()
    {
        gcAllocCountPerFrameRecorder = ProfilerRecorder.StartNew(ProfilerCategory.Memory, "GC.Alloc",
            // Set recorder buffer size
            30,  // Collect 30 values
            // Set buffer behavior to be round-robin
            ProfilerRecorderOptions.WrapAroundWhenCapacityReached | // 30 values become last 30 values
            // All samples in a frame will be summed up and put into a buffer as a single value
                ProfilerRecorderOptions.SumAllSamplesInFrame); // 30 last values become 30 last frame values of accumulated per-frame GC.Collect samples on all threads
    }

    void OnDisable()
    {
        // Always dispose recorder when not needed to avoid memory leak and additional calculations
        gcAllocCountPerFrameRecorder.Dispose();
    }

    double CalculateAverageCountPerFrame(ProfilerRecorder r)
    {
        int count = r.Count;
        double acc = 0;
        for (var i = 0; i < count; ++i)
        {
            // Get the number of GC.Count samples that were accumulated per frame
            acc += r.GetSample(i).Count;
        }
        return count > 0 ? acc / count : 0;
    }

    void OnGUI()
    {
        GUI.TextArea(new Rect(10, 30, 350, 20), $"GC.Alloc count: {CalculateAverageCountPerFrame(gcAllocCountPerFrameRecorder)}");
    }
}
```

Additional resources: [ProfilerRecorder](Unity.Profiling.ProfilerRecorder.md), [ProfilerRecorder.GetSample](Unity.Profiling.ProfilerRecorder.GetSample.md).

### Properties

| Property | Description |
| --- | --- |
| [Count](Unity.Profiling.ProfilerRecorderSample.Count.md) | Sample count. |
| [Value](Unity.Profiling.ProfilerRecorderSample.Value.md) | Raw sample value. |
