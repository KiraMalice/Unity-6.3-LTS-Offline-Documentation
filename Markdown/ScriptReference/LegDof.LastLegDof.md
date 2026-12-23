---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LegDof.LastLegDof.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LegDof.LastLegDof.html"
source_sha256: fedf059c99eecde416ce2c21dde9f548e448a4ea8dea0bbc934d31a87638d1d6
---

# [LegDof](LegDof.md).LastLegDof

## Declaration

```csharp

```

### Description

The last value of the [LegDof](LegDof.md) enum.

This value can be used in `for` loops.

```csharp
using UnityEngine;

using UnityEngine.Animations;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        for (int i = 0; i < (int)LegDof.LastLegDof; ++i)
        {
            var handle = new MuscleHandle(HumanPartDof.LeftLeg, (LegDof)i);
            Debug.Log(handle.name);
        }
    }
}
```
