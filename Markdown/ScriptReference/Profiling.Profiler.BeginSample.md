---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.BeginSample.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.BeginSample.html"
source_sha256: d82134bd653101fbddd11c3af52d51964671a9f8ae5496661f8b37407aaf2d17
---

# [Profiler](Profiling.Profiler.md).BeginSample

## Declaration

```csharp
public static void BeginSample(string name);
```

## Declaration

```csharp
public static void BeginSample(string name,
Object targetObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | A string to identify the sample in the Profiler window. |
| targetObject | An object that provides context to the sample,. |

### Description

Begin profiling a piece of code with a custom label.

The Profiler displays the sample in the Hierarchy and Timeline views. The sample is nested under the events or functional calls that lead to the execution of the sampled code. For example, a sample placed in Update displays under `Update.ScriptRunBehaviourUpdate` in the Profiler Hierarchy and Timeline views. If you supply a `targetObject`, then you can click on the sample in the Profiler Timeline to select that object in the Editor (when profiling from the Editor Play mode).  
  
Profiler.BeginSample is conditionally compiled away using ConditionalAttribute.
Thus it will have zero overhead, when it is deployed in non-Development Build.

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

Additional resources: [Profiler.EndSample](Profiling.Profiler.EndSample.md), [ProfilerCPU](../Manual/ProfilerCPU.md).
