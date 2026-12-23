---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Sampler.Get.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Sampler.Get.html"
source_sha256: 1ff7e3214145a3b10c8d3dbe83b4d30d00bd3d4652b5494ef2323cd30e26dab7
---

# [Sampler](Profiling.Sampler.md).Get

## Declaration

```csharp
public static Profiling.Sampler Get(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Profiler Sampler name. |

### Returns

**Sampler**
[Sampler](Profiling.Sampler.md) object which represents specific profiler label.

### Description

Returns [Sampler](Profiling.Sampler.md) object for the specific CPU Profiler label.

You can use this function to get a Sampler associated with a built-in or custom label. The *name* parameter is the same you can see in Hierarchy view of the [Profiler Window](../Manual/ProfilerCPU.md).
If label with the specified *name* parameter does not exist or not available in the Player, an invalid Sampler object will be returned. You can use [Sampler.isValid](Profiling.Sampler-isValid.md) to verify if Sampler is valid.

```csharp
using UnityEngine;
using UnityEngine.Profiling;

public class ExampleClass : MonoBehaviour
{
    Sampler sampler;
    void Start()
    {
        sampler = Sampler.Get("BehaviourUpdate");
    }
}
```

**Get** can be used to obtain any existing Sampler including custom Sampler. Return value is always Sampler type and can not be casted to CustomSampler.  
  
**Note:** At the moment all built-in counters are available only in the Editor and Development Players. **Get** in non-Development Players returns invalid Sampler.  
  
Additional resources: [Sampler](Profiling.Sampler.md), [Sampler.isValid](Profiling.Sampler-isValid.md), [CPU Usage Profiler](../Manual/ProfilerCPU.md).
