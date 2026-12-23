---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.EndSample.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.EndSample.html"
source_sha256: d2b1e0ec74896e15eb87af5f938aa95e70fa288cc587016ab4af8bb63618483d
---

# [Profiler](Profiling.Profiler.md).EndSample

## Declaration

```csharp
public static void EndSample();
```

### Description

Ends the current profiling sample.

The Profiler displays samples in its Hierarchy and Timeline views.

```csharp
using UnityEngine;
using System.Collections;
using UnityEngine.Profiling;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        Profiler.BeginSample("MyPieceOfCode");
        // Code to measure...
        Profiler.EndSample();
    }
}
```

Additional resources: [Profiler.BeginSample](Profiling.Profiler.BeginSample.md), [Profiler](../Manual/Profiler.md).
