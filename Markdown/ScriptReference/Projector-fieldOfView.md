---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Projector-fieldOfView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Projector-fieldOfView.html"
source_sha256: e9f8b191de2bc21410d32d2ca6ec012d692b3a16ad0664b87f603a763c5fd2f3
---

# [Projector](Projector.md).fieldOfView

[Switch to Manual](../Manual/class-Projector.md "Go to Projector Component in the Manual")

## Declaration

```csharp
public float fieldOfView;
```

### Description

The field of view of the projection in degrees.

This is the vertical field of view; horizontal FOV varies depending on the [aspectRatio](Projector-aspectRatio.md).
Field of view is ignored when projector is orthographic (see [orthographic](Projector-orthographic.md)).
Additional resources: [projector component](../Manual/class-Projector.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Get the projector
        Projector proj = GetComponent<Projector>();
        // Use it
        proj.fieldOfView = 80.0f;
    }
}
```
