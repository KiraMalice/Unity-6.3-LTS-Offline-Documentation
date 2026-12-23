---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HeadDof.LastHeadDof.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HeadDof.LastHeadDof.html"
source_sha256: 9ae1bb53fbdc1ebcf41e8b179bdc17793541345e88ab1c011ab706be97c78e76
---

# [HeadDof](HeadDof.md).LastHeadDof

## Declaration

```csharp

```

### Description

The last value of the [HeadDof](HeadDof.md) enum.

This value can be used in `for` loops.

```csharp
using UnityEngine;

using UnityEngine.Animations;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        for (int i = 0; i < (int)HeadDof.LastHeadDof; ++i)
        {
            var handle = new MuscleHandle((HeadDof)i);
            Debug.Log(handle.name);
        }
    }
}
```
