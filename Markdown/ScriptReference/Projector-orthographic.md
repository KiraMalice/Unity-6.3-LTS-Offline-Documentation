---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Projector-orthographic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Projector-orthographic.html"
source_sha256: cc16c1f43710365cb2a4c04b4bf52e7a078aadc535b1ee0b7cc0bda7b94f1f18
---

# [Projector](Projector.md).orthographic

[Switch to Manual](../Manual/class-Projector.md "Go to Projector Component in the Manual")

## Declaration

```csharp
public bool orthographic;
```

### Description

Is the projection orthographic (*true*) or perspective (*false*)?

When orthographic is *true*, projection is defined by [orthographicSize](Projector-orthographicSize.md).  
When orthographic is *false*, projection is defined by [fieldOfView](Projector-fieldOfView.md).
Additional resources: [projector component](../Manual/class-Projector.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Projector proj = GetComponent<Projector>();
        proj.orthographic = true;
    }
}
```
