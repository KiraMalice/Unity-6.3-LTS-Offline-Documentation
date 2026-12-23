---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerRecorder.Reset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerRecorder.Reset.html"
source_sha256: ec25443dba52b2b6b573179ec196bafa0d5cdddad031eac445cf3b49e5bc430d
---

# [ProfilerRecorder](Unity.Profiling.ProfilerRecorder.md).Reset

## Declaration

```csharp
public void Reset();
```

### Description

Stops data collection and clears collected samples.

Sets [Count](Unity.Profiling.ProfilerRecorder.Count.md) to 0 and [WrappedAround](Unity.Profiling.ProfilerRecorder.WrappedAround.md) to false and stops collection.

```csharp
using Unity.Profiling;
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    ProfilerRecorder recorder;

    void OnEnable()
    {
        recorder = new ProfilerRecorder("MyMarker", 1);
        recorder.Start();
    }

    void OnDisable()
    {
        recorder.Dispose();
    }

    void Update()
    {
        recorder.Reset();
        recorder.Start();
    }

    void LateUpdate()
    {
        Debug.Log("MyMarker costs between Update and LateUpdate, ms: " + recorder.CurrentValue);
    }
}
```

**Note:**
  
  
If *Reset* is used every frame, the [LastValue](Unity.Profiling.ProfilerRecorder.LastValue.md) and [LastValueAsDouble](Unity.Profiling.ProfilerRecorder.LastValueAsDouble.md) properties will be 0.
