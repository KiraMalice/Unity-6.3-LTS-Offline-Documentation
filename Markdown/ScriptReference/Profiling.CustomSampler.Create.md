---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.CustomSampler.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.CustomSampler.Create.html"
source_sha256: 6317c8391afe8228614b8086ccd6b2886327023dfcf57eb972e515ddad8ad0cc
---

# [CustomSampler](Profiling.CustomSampler.md).Create

## Declaration

```csharp
public static Profiling.CustomSampler Create(string name,
bool collectGpuData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the Sampler. |
| collectGpuData | Specifies whether this Sampler records GPU timings. If you want the Sampler to record GPU timings, set this to true. |

### Returns

**CustomSampler**
[CustomSampler](Profiling.CustomSampler.md) object or *null* if a built-in Sampler with the same name exists.

### Description

Creates a new CustomSampler for profiling parts of your code.

Multiple calls with the same *name* parameter return different [CustomSampler](Profiling.CustomSampler.md) objects which refer to the same native representation.
CustomSampler represents scripting profiler label.  
  
Method throws **ArgumentNullException** when used with *null* string.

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

Additional resources: [CustomSampler.Begin](Profiling.CustomSampler.Begin.md), [Sampler.Get](Profiling.Sampler.Get.md).
