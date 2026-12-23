---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanTrait.GetMuscleDefaultMax.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanTrait.GetMuscleDefaultMax.html"
source_sha256: 455e47e9de83cdf756190d2cbf0ab7c028349f90e0793747b88527af7d3a6b09
---

# [HumanTrait](HumanTrait.md).GetMuscleDefaultMax

## Declaration

```csharp
public static float GetMuscleDefaultMax(int i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| i | Muscle index. |

### Description

Get the default maximum value of rotation for a muscle in degrees.

The default maximum applies to all three axes of rotation for the muscle. The indexing order for the muscles is the same as that of the [MuscleName](HumanTrait.MuscleName.md) array.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        string[] muscleName = HumanTrait.MuscleName;
        for (int i = 0; i < HumanTrait.BoneCount; ++i)
        {
            Debug.Log(muscleName[i] + " min: " + HumanTrait.GetMuscleDefaultMin(i) + " max: " + HumanTrait.GetMuscleDefaultMax(i));
        }
    }
}
```

Additional resources: [HumanLimit.max](HumanLimit-max.md), [HumanTrait.GetMuscleDefaultMin](HumanTrait.GetMuscleDefaultMin.md).
