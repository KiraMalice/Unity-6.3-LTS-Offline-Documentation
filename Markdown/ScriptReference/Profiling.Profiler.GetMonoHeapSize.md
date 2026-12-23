---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.GetMonoHeapSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.GetMonoHeapSize.html"
source_sha256: 13ff029a7fb6b5578d5946fd5b0eeacab068e40414038b4a2ed07fa8484aacce
---

**Method group is Obsolete**

# [Profiler](Profiling.Profiler.md).GetMonoHeapSize

## Declaration

```csharp
Obsolete 


public static uint GetMonoHeapSize();
```

### Description

Returns the size of the mono heap.

This is the reserved system memory that Mono is using for allocations.

```csharp
using UnityEngine;
using UnityEngine.Profiling;

public class Example : MonoBehaviour
{
    void Update()
    {
        #if ENABLE_PROFILER
        Debug.Log("Allocated Mono heap size" + Profiler.GetMonoHeapSize() + "Bytes");
        #endif
    }
}
```
