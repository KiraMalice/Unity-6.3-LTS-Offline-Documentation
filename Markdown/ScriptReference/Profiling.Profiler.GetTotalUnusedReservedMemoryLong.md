---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.GetTotalUnusedReservedMemoryLong.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.GetTotalUnusedReservedMemoryLong.html"
source_sha256: ac68c2d6b593c621e8e65be5474c56ce18396fcdc053ed5d98c40f49770b39c5
---

# [Profiler](Profiling.Profiler.md).GetTotalUnusedReservedMemoryLong

## Declaration

```csharp
public static long GetTotalUnusedReservedMemoryLong();
```

### Returns

**long**
The amount of unused memory in the reserved pools. This returns 0 if the Profiler is not available.

### Description

Unity allocates memory in pools for usage when unity needs to allocate memory. This function returns the amount of unused memory in these pools.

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
