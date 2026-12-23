---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerRecorder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerRecorder.html"
source_sha256: 56a641fef931117104cd3222c1f315c1a98436145a8fb941fb9e134c7b9caa76
---

# ProfilerRecorder

struct in
Unity.Profiling

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Records the Profiler metric data that a Profiler marker or counter produces.

Use ProfilerRecorder to access performance metrics that the Profiler exposes. You can use it to read Profiler counter data such as memory or render statistics, and Profiler marker timing data in a uniform way.  
  
You can use this API in Editor and Player builds, including Release Players.
Use [ProfilerRecorderHandle.GetAvailable](Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderHandle.GetAvailable.md) to get the full list of supported metrics.
For a list of built-in Profiler markers and counters available, refer to [Profiler markers reference](../Manual/profiler-markers.md) and [Profiler counters reference](../Manual/profiler-counters-reference.md).  
  
The following example demonstrates how you can use ProfilerRecorder to get memory and timing statistics.

```csharp
using System.Collections.Generic;
using System.Text;
using Unity.Profiling;
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    string statsText;
    ProfilerRecorder systemMemoryRecorder;
    ProfilerRecorder gcMemoryRecorder;
    ProfilerRecorder mainThreadTimeRecorder;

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

    void OnEnable()
    {
        systemMemoryRecorder = ProfilerRecorder.StartNew(ProfilerCategory.Memory, "System Used Memory");
        gcMemoryRecorder = ProfilerRecorder.StartNew(ProfilerCategory.Memory, "GC Reserved Memory");
        mainThreadTimeRecorder = ProfilerRecorder.StartNew(ProfilerCategory.Internal, "Main Thread", 15);
    }

    void OnDisable()
    {
        systemMemoryRecorder.Dispose();
        gcMemoryRecorder.Dispose();
        mainThreadTimeRecorder.Dispose();
    }

    void Update()
    {
        var sb = new StringBuilder(500);
        sb.AppendLine($"Frame Time: {GetRecorderFrameAverage(mainThreadTimeRecorder) * (1e-6f):F1} ms");
        sb.AppendLine($"GC Memory: {gcMemoryRecorder.LastValue / (1024 * 1024)} MB");
        sb.AppendLine($"System Memory: {systemMemoryRecorder.LastValue / (1024 * 1024)} MB");
        statsText = sb.ToString();
    }

    void OnGUI()
    {
        GUI.TextArea(new Rect(10, 30, 250, 50), statsText);
    }
}
```

**Note:**
  
ProfilerRecorder allocates unmanaged resources and implements IDisposable interface. Use [Dispose](Unity.Profiling.ProfilerRecorder.Dispose.md) to free resources when you no longer need to record statistics.  
  
ProfilerRecorder gives you access to Unity metrics in two modes: immediate access to a value of a counter, and the counter value when the frame ends.
Additional resources: [CurrentValue](Unity.Profiling.ProfilerRecorder.CurrentValue.md), [LastValue](Unity.Profiling.ProfilerRecorder.LastValue.md), [GetSample](Unity.Profiling.ProfilerRecorder.GetSample.md), [ProfilerRecorderHandle.GetAvailable](Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderHandle.GetAvailable.md).

### Properties

| Property | Description |
| --- | --- |
| [Capacity](Unity.Profiling.ProfilerRecorder.Capacity.md) | Maximum amount of samples ProfilerRecorder can capture. |
| [Count](Unity.Profiling.ProfilerRecorder.Count.md) | Collected samples count. |
| [CurrentValue](Unity.Profiling.ProfilerRecorder.CurrentValue.md) | Gets current value of the Profiler metric. |
| [CurrentValueAsDouble](Unity.Profiling.ProfilerRecorder.CurrentValueAsDouble.md) | Gets current value of the Profiler metric as double value. |
| [DataType](Unity.Profiling.ProfilerRecorder.DataType.md) | Value data type of the Profiler metric. |
| [IsRunning](Unity.Profiling.ProfilerRecorder.IsRunning.md) | Indicates if ProfilerRecorder is attached to the Profiler metric. |
| [LastValue](Unity.Profiling.ProfilerRecorder.LastValue.md) | Gets the last value collected by the ProfilerRecorder. |
| [LastValueAsDouble](Unity.Profiling.ProfilerRecorder.LastValueAsDouble.md) | Gets the last value collected by the ProfilerRecorder as double. |
| [UnitType](Unity.Profiling.ProfilerRecorder.UnitType.md) | Unit type. |
| [Valid](Unity.Profiling.ProfilerRecorder.Valid.md) | Indicates whether ProfilerRecorder is associated with a valid Profiler marker or counter. |
| [WrappedAround](Unity.Profiling.ProfilerRecorder.WrappedAround.md) | Indicates if ProfilerRecorder capacity has been exceeded. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ProfilerRecorder](Unity.Profiling.ProfilerRecorder-ctor.md) | Constructs ProfilerRecorder instance with a Profiler metric name and category. |

### Public Methods

| Method | Description |
| --- | --- |
| [CopyTo](Unity.Profiling.ProfilerRecorder.CopyTo.md) | Copies collected samples to the destination array. |
| [Dispose](Unity.Profiling.ProfilerRecorder.Dispose.md) | Releases unmanaged instance of the ProfilerRecorder. |
| [GetSample](Unity.Profiling.ProfilerRecorder.GetSample.md) | Gets sample data. |
| [Reset](Unity.Profiling.ProfilerRecorder.Reset.md) | Stops data collection and clears collected samples. |
| [Start](Unity.Profiling.ProfilerRecorder.Start.md) | Start data collection. |
| [Stop](Unity.Profiling.ProfilerRecorder.Stop.md) | Stops data collection. |
| [ToArray](Unity.Profiling.ProfilerRecorder.ToArray.md) | Use to convert collected samples to an array. |

### Static Methods

| Method | Description |
| --- | --- |
| [StartNew](Unity.Profiling.ProfilerRecorder.StartNew.md) | Initialize a new instance of ProfilerRecorder and start data collection. |
