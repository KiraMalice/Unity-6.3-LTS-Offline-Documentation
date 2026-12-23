---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BodyDof.LastBodyDof.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BodyDof.LastBodyDof.html"
source_sha256: f55452beedf7e87603003d4f301ac22ee7f462c373b56b97454df0c08072c43e
---

# [BodyDof](BodyDof.md).LastBodyDof

## Declaration

```csharp

```

### Description

The last value of the [BodyDof](BodyDof.md) enum.

This value can be used in `for` loops.

```csharp
using UnityEngine;

using UnityEngine.Animations;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        for (int i = 0; i < (int)BodyDof.LastBodyDof; ++i)
        {
            var handle = new MuscleHandle((BodyDof)i);
            Debug.Log(handle.name);
        }
    }
}
```
