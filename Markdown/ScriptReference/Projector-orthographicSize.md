---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Projector-orthographicSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Projector-orthographicSize.html"
source_sha256: df5700e4448d2de59e4f9fde2d14c0f4ec8c3bd8add4afbe7e6582b9ad71b5a6
---

# [Projector](Projector.md).orthographicSize

[Switch to Manual](../Manual/class-Projector.md "Go to Projector Component in the Manual")

## Declaration

```csharp
public float orthographicSize;
```

### Description

Projection's half-size when in orthographic mode.

This is half of the vertical size of the projection volume. Horizontal projection
size varies depending on [aspectRatio](Projector-aspectRatio.md).
Orthographic size is ignored when projection is not orthographic (see [orthographic](Projector-orthographic.md)).
Additional resources: [projector component](../Manual/class-Projector.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Projector proj = GetComponent<Projector>();
        proj.orthographic = true;
        proj.orthographicSize = 2.0f;
    }
}
```
