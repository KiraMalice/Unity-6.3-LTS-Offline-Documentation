---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArmDof.LastArmDof.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArmDof.LastArmDof.html"
source_sha256: 5e0bae464ea7423606fc7c1d4f8e44bc5ea282508b99ae08df0c51981ddc2a45
---

# [ArmDof](ArmDof.md).LastArmDof

## Declaration

```csharp

```

### Description

The last value of the [ArmDof](ArmDof.md) enum.

This value can be used in `for` loops.

```csharp
using UnityEngine;

using UnityEngine.Animations;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        for (int i = 0; i < (int)ArmDof.LastArmDof; ++i)
        {
            var handle = new MuscleHandle(HumanPartDof.LeftArm, (ArmDof)i);
            Debug.Log(handle.name);
        }
    }
}
```
