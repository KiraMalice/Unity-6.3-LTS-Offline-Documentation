---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FingerDof.LastFingerDof.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FingerDof.LastFingerDof.html"
source_sha256: 19a427deaa1cc3aff2c2552cbd8d091b3d6c67c329d132457ef08ca6d1bfc5c4
---

# [FingerDof](FingerDof.md).LastFingerDof

## Declaration

```csharp

```

### Description

The last value of the [FingerDof](FingerDof.md) enum.

This value can be used in `for` loops.

```csharp
using UnityEngine;

using UnityEngine.Animations;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        for (int i = 0; i < (int)FingerDof.LastFingerDof; ++i)
        {
            var handle = new MuscleHandle(HumanPartDof.LeftThumb, (FingerDof)i);
            Debug.Log(handle.name);
        }
    }
}
```
