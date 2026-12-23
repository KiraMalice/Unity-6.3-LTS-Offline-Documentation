---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Sampler-isValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Sampler-isValid.html"
source_sha256: a23506bddfdf847749073b7c038306fccea9bc724eccab50f846027223c49b63
---

# [Sampler](Profiling.Sampler.md).isValid

## Declaration

```csharp
public bool isValid;
```

### Description

Returns true if Sampler is valid. (Read Only)

Invalid Sampler represents non-existing Profiler label.  
  
**Note:** At the moment all built-in counters are available only in the Editor and Development Players. [Sampler.Get](Profiling.Sampler.Get.md) in non-Development Players returns invalid Sampler.

```csharp
using UnityEngine;
using UnityEngine.Profiling;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        var sampler = Sampler.Get("BehaviourUpdate");
        if (sampler.isValid)
            Debug.Log("Retrieved a Sampler for BehaviourUpdate!");

        sampler = Sampler.Get("TerrainRenderer");
        if (!sampler.isValid)
            Debug.Log("Profiler label TerrainRenderer does not exist!");
    }
}
```
