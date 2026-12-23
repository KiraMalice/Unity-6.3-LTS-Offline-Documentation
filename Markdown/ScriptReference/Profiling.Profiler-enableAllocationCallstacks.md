---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler-enableAllocationCallstacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler-enableAllocationCallstacks.html"
source_sha256: 4d4d029b8fb8de0f792ba4da8b4168d44e2d3905c57cbf1f66f507826eef5e87
---

# [Profiler](Profiling.Profiler.md).enableAllocationCallstacks

## Declaration

```csharp
public static bool enableAllocationCallstacks;
```

### Description

Enables the recording of callstacks for managed allocations.

When enabled, the Unity player saves callstack for each managed allocation sample which is known as *GC.Alloc*. You can see the callstacks in the Timeline View or in the Object Details pane of the Hierarchy View when selecting the *GC.Alloc* sample.  
  
You must also set [Profiler.enabled](Profiling.Profiler-enabled.md) to `true` in order to start the capture.

```csharp
using UnityEngine;
using System.Collections;
using UnityEngine.Profiling;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Profiler.logFile = "mylog"; //Also supports passing "myLog.raw"
        Profiler.enableBinaryLog = true;
        Profiler.enableAllocationCallstacks = true;
        Profiler.enabled = true;

        // Optional, if more memory is needed for the buffer
        Profiler.maxUsedMemory = 256 * 1024 * 1024;
    }
}
```

**Note:**
Callstacks capture adds noticable performance overhead to the profiling for every managed allocation.
