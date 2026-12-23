---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Recorder-elapsedNanoseconds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Recorder-elapsedNanoseconds.html"
source_sha256: 2ffa2adb16752db9ae030d98d9179a7d6a5e5fa85d707d43515c3aa973a35e1c
---

# [Recorder](Profiling.Recorder.md).elapsedNanoseconds

## Declaration

```csharp
public long elapsedNanoseconds;
```

### Description

Accumulated time of Begin/End pairs for the previous frame in nanoseconds. (Read Only)

Long-lasting operations (for example, on a preloading thread) might not end within a single frame. In this case, **elapsedNanoseconds** is calculated until the end of the frame, so you can always see activity for these operations.

```csharp
using UnityEngine;
using UnityEngine.Profiling;

public class ExampleClass : MonoBehaviour
{
    Recorder behaviourUpdateRecorder;
    void Start()
    {
        behaviourUpdateRecorder = Recorder.Get("BehaviourUpdate");
        behaviourUpdateRecorder.enabled = true;
    }

    void Update()
    {
        if (behaviourUpdateRecorder.isValid)
            Debug.Log("BehaviourUpdate time: " + behaviourUpdateRecorder.elapsedNanoseconds);
    }
}
```

Use *elapsedNanoseconds* to retrieve timings of a code tagged with [ProfilerMarker.Auto](Unity.Profiling.ProfilerMarker.Auto.md).

```csharp
using UnityEngine;
using UnityEngine.Profiling;

public class Example
{
    public static void TimeSynchronousMethodWithMarkers()
    {
        var recorder = Recorder.Get("MyMarker");
        recorder.enabled = true; // Start measurements

        // Call method which uses MyMarker
        // MyMethod();

        recorder.enabled = false; // Stops measurements and makes data available immediately
        Debug.Log("MyMarker total time, ns: " + recorder.elapsedNanoseconds);
    }
}
```

In synchronous measurements that don't involve a frame change, *elapsedNanoseconds* only becomes a non-zero value after the Recorder is disabled.
