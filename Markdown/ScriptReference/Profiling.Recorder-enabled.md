---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Recorder-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Recorder-enabled.html"
source_sha256: 7371e6b138111b6974815a8171b73851fe9e306b065751837a9bff506d850d3d
---

# [Recorder](Profiling.Recorder.md).enabled

## Declaration

```csharp
public bool enabled;
```

### Description

Enables recording.

When enabled Recorder collects data regardless of Profiler being enabled or not.  
  
**Note:**  
Set to *false* to make measurements available immediately for synchronous testing scenarious.

```csharp
using UnityEngine;
using UnityEngine.Profiling;

public class Example
{
    public static void TimeSynchronousMethodWithMarkers()
    {
        var recorder = Recorder.Get("MyMarker");
        recorder.enabled = true; // Starts measurements

        // Call method which uses MyMarker
        // MyMethod();

        recorder.enabled = false; // Stops measurements and makes data available immediately
        Debug.Log("MyMarker total time, ns: " + recorder.elapsedNanoseconds);
    }
}
```
