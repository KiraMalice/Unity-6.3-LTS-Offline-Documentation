---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.CustomSampler.End.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.CustomSampler.End.html"
source_sha256: a5b4683d49d27235f353945d12bbe8ab1d3cc2f07593e2680892b773224e587e
---

# [CustomSampler](Profiling.CustomSampler.md).End

## Declaration

```csharp
public void End();
```

### Description

End profiling a piece of code with a custom label.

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
  
Additional resources: [CustomSampler.Begin](Profiling.CustomSampler.Begin.md), [CustomSampler.Create](Profiling.CustomSampler.Create.md), [ProfilerCPU](../Manual/ProfilerCPU.md).
