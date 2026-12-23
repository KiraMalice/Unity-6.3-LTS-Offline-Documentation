---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.GetAllocatedMemoryForGraphicsDriver.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.GetAllocatedMemoryForGraphicsDriver.html"
source_sha256: 9213eaeb05d094e308f37aa9e45e53f4cd0838ef54c49bda7b2b6dbde38f63cc
---

# [Profiler](Profiling.Profiler.md).GetAllocatedMemoryForGraphicsDriver

## Declaration

```csharp
public static long GetAllocatedMemoryForGraphicsDriver();
```

### Returns

**long**
Estimated used graphics memory in bytes. Returns 0 in Release Players.

### Description

Returns the estimated amount of allocated memory for the graphics driver, in bytes.

Use to obtain a value of the graphics memory used by all allocated graphics resources such as textures, meshes, compute and geometry buffers. The value is estimated based on the properties of created graphics resources which are allocated using graphics scripting API as well as internal graphics resources used by the Unity engine.  
  
**Note:** Only available in development players and the Unity Editor.

```csharp
using UnityEngine;
using UnityEngine.Profiling;

public class ExampleClass : MonoBehaviour
{
    void Update()
    {
            Debug.Log("Estimated used graphics memory: " + Profiler.GetAllocatedMemoryForGraphicsDriver() + " Bytes");
    }
}
```

Additional resources: [GetTotalReservedMemoryLong](Profiling.Profiler.GetTotalReservedMemoryLong.md).
