---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Projector-nearClipPlane.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Projector-nearClipPlane.html"
source_sha256: cd197e287ce581e80a019fec5eb0d51a9f49aadfd0e6580e44d39526583e246d
---

# [Projector](Projector.md).nearClipPlane

[Switch to Manual](../Manual/class-Projector.md "Go to Projector Component in the Manual")

## Declaration

```csharp
public float nearClipPlane;
```

### Description

The near clipping plane distance.

The projector will not affect anything that is nearer than this distance.
Additional resources: [projector component](../Manual/class-Projector.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Projector proj = GetComponent<Projector>();
        proj.nearClipPlane = 0.5f;
    }
}
```
