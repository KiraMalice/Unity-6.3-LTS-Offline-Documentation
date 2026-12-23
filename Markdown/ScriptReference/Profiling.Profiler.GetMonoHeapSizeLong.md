---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.GetMonoHeapSizeLong.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.GetMonoHeapSizeLong.html"
source_sha256: a167ee36633c90a2ca331c65694c8c28cddb60151ace0fa32ea603cfdf1baa97
---

# [Profiler](Profiling.Profiler.md).GetMonoHeapSizeLong

## Declaration

```csharp
public static long GetMonoHeapSizeLong();
```

### Returns

**long**
The size of the managed heap.

### Description

Returns the size of the reserved space for managed-memory.

This will grow when the total allocated managed-memory exceeds the currently reserved amount.
The size of the reserved space for managed allocations, will also have an effect on how frequent the garbage collector will run, and how long it takes to make a garbage collection. The larger the heap, the longer it takes, but the less often it will run.  
  
**Note**: This API is available even when the rest of Profiler class is not available (ie, in release builds).

```csharp
using UnityEngine;
using UnityEngine.Profiling;

public class ExampleClass : MonoBehaviour
{
    void Update()
    {
        Debug.Log("Allocated Mono heap size" + Profiler.GetMonoHeapSizeLong() + "Bytes");
    }
}
```
