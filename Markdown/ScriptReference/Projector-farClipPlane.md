---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Projector-farClipPlane.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Projector-farClipPlane.html"
source_sha256: 2e9a664c960dbd580ee177971c963ea71383c864f24220c2dd59234678742543
---

# [Projector](Projector.md).farClipPlane

[Switch to Manual](../Manual/class-Projector.md "Go to Projector Component in the Manual")

## Declaration

```csharp
public float farClipPlane;
```

### Description

The far clipping plane distance.

The projector will not affect anything that is further than this distance.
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
        proj.farClipPlane = 20.0f;
    }
}
```
