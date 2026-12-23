---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.CustomSampler.Begin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.CustomSampler.Begin.html"
source_sha256: 7af858768d0dd67bf9d70521067fe709434de40b6aeea2cba8c4583cd0aec41e
---

# [CustomSampler](Profiling.CustomSampler.md).Begin

## Declaration

```csharp
public void Begin();
```

## Declaration

```csharp
public void Begin(Object targetObject);
```

### Description

Begin profiling a piece of code with a custom label defined by this instance of [CustomSampler](Profiling.CustomSampler.md).

This will show up in the Profiler hierarchy.

```csharp
using UnityEngine;
using UnityEngine.Profiling;

public class ExampleClass : MonoBehaviour
{
    CustomSampler sampler;
    void Start()
    {
        sampler = CustomSampler.Create("MyCustomSampler");
    }

    void Update()
    {
        sampler.Begin();
        // do something that takes a lot of time
        sampler.End();
    }
}
```

Profiler.BeginSample is conditionally compiled away using ConditionalAttribute.
Thus it will have zero overhead, when it is deployed in non-Development Build.  
  
Additional resources: [CustomSampler.End](Profiling.CustomSampler.End.md), [CustomSampler.Create](Profiling.CustomSampler.Create.md), [ProfilerCPU](../Manual/ProfilerCPU.md).
