---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanTrait.GetMuscleDefaultMin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanTrait.GetMuscleDefaultMin.html"
source_sha256: 3f0b9465d48fe068dc98434ad8cc0bac4c7687a1b0ce3123b2444262bb9983c5
---

# [HumanTrait](HumanTrait.md).GetMuscleDefaultMin

## Declaration

```csharp
public static float GetMuscleDefaultMin(int i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| i | Muscle index. |

### Description

Get the default minimum value of rotation for a muscle in degrees.

The default minimum applies to all three axes of rotation for the muscle. The indexing order for the muscles is the same as that of the [MuscleName](HumanTrait.MuscleName.md) array.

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

Additional resources: [HumanLimit.min](HumanLimit-min.md), [HumanTrait.GetMuscleDefaultMax](HumanTrait.GetMuscleDefaultMax.md).
