---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Projector-aspectRatio.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Projector-aspectRatio.html"
source_sha256: 52102d6e744fa64dac6c3022fd02961551fd4174eef48f9c1ad3076ff6a47c1e
---

# [Projector](Projector.md).aspectRatio

[Switch to Manual](../Manual/class-Projector.md "Go to Projector Component in the Manual")

## Declaration

```csharp
public float aspectRatio;
```

### Description

The aspect ratio of the projection.

This is projection width divided by height. An aspect ratio of 1.0
makes the projection square; a ratio of 2.0 makes it twice as wide
than high.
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
        proj.aspectRatio = 2.0f;
    }
}
```
