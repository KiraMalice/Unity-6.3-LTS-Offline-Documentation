---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.GetTotalReservedMemoryLong.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.GetTotalReservedMemoryLong.html"
source_sha256: aa7966c779196557eca1d3f50638371ffa35f0c92ac59625e23131d3cc3bf070
---

# [Profiler](Profiling.Profiler.md).GetTotalReservedMemoryLong

## Declaration

```csharp
public static long GetTotalReservedMemoryLong();
```

### Returns

**long**
Memory reserved by Unity in bytes. This returns 0 if the Profiler is not available.

### Description

The total memory Unity has reserved.

This function returns the total memory Unity has reserved for current and future allocations. If the reserved memory is fully used, Unity will allocate more memory from the system as required.

```csharp
using UnityEngine;
using UnityEngine.Profiling;

public class Example : MonoBehaviour
{
    void Update()
    {
        Debug.Log("Total Reserved memory by Unity: " + Profiler.GetTotalReservedMemoryLong() + "Bytes");
        Debug.Log("- Allocated memory by Unity: " + Profiler.GetTotalAllocatedMemoryLong() + "Bytes");
        Debug.Log("- Reserved but not allocated: " + Profiler.GetTotalUnusedReservedMemoryLong() + "Bytes");
    }
}
```
