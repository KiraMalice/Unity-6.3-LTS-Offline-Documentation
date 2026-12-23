---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.GetMonoUsedSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.GetMonoUsedSize.html"
source_sha256: c55a866c91597df91c456505e17f7f362ce4b4e5a827e25874bc51a5db79842e
---

**Method group is Obsolete**

# [Profiler](Profiling.Profiler.md).GetMonoUsedSize

## Declaration

```csharp
Obsolete 


public static uint GetMonoUsedSize();
```

### Description

Returns the used size from mono.

This is the amount of allocated memory for non collected objects in Mono memory
always call GC.Collect before this call, as non referenced objects will still
take up space untill they are collected. If not Collecting, this will display an
ever growing number untill Collect is called elsewhere.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Update()
    {
    #if ENABLE_PROFILER
        System.GC.Collect();
        Debug.Log("Mono used size" + UnityEngine.Profiling.Profiler.GetMonoUsedSize() + "Bytes");
            #endif
    }
}
```
