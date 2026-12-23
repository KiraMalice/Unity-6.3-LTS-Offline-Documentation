---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.IgnoredByDeepProfilerAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.IgnoredByDeepProfilerAttribute.html"
source_sha256: d161f35e6492cbf1e4095489dfada2eca3053570b2227e2f2c35f0128c98af6e
---

# IgnoredByDeepProfilerAttribute

class in
Unity.Profiling

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

IgnoredByDeepProfilerAttribute prevents Unity Profiler from capturing method calls.

When you capture data with Unity Profiler in Deep Profiler mode, Unity registers entrance and exit to each function. In some cases, you want some code to be ignored. This can happen for instance if it is some kind of wrapper or method or class that adds too much clutter to the Profiler Time Line view.
You can apply the [IgnoredByDeepProfiler] attribute to classes, structures, and methods. [IgnoredByDeepProfiler] works for both the Mono and IL2CPP scripting backends.

```csharp
using UnityEngine;
using Unity.Profiling;

[IgnoredByDeepProfiler]
public class NewBehaviourScript : MonoBehaviour
{
    void Start()
    {
    }
}
```
