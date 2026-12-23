---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerRecorder.GetSample.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerRecorder.GetSample.html"
source_sha256: e195ad109611b75480780403d3a0158a7d30e2d11171693cb9060d8fb617d0b3
---

# [ProfilerRecorder](Unity.Profiling.ProfilerRecorder.md).GetSample

## Declaration

```csharp
public Unity.Profiling.ProfilerRecorderSample GetSample(int index);
```

### Description

Gets sample data.

Use to obtain sample data.

```csharp
using Unity.Profiling;
using UnityEngine;

public class FrameTimeScript : MonoBehaviour
{
    ProfilerRecorder frameTimeRecorder;

    void OnEnable()
    {
        frameTimeRecorder = ProfilerRecorder.StartNew(ProfilerCategory.Internal, "Main Thread", 30);
    }

    void OnDisable()
    {
        frameTimeRecorder.Dispose();
    }

    double CalculateAverageFromSampleValuesPerFrame(ProfilerRecorder r)
    {
        int count = r.Count;
        double acc = 0;
        for (var i = 0; i < count; ++i)
        {
            acc += r.GetSample(i).Value;
        }
        return count > 0 ? acc / count : 0;
    }

    void OnGUI()
    {
        GUI.TextArea(new Rect(10, 30, 350, 20), $"Frame time: {CalculateAverageFromSampleValuesPerFrame(frameTimeRecorder) * 1e-6:0.00}ms");
    }
}
```
