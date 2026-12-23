---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderSettings-flareStrength.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderSettings-flareStrength.html"
source_sha256: 9a5c8a5952ee6e6a8e557eddd23805fbeedf733287fadb36d18738105514fe9a
---

# [RenderSettings](RenderSettings.md).flareStrength

## Declaration

```csharp
public static float flareStrength;
```

### Description

The intensity of all flares in the Scene.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void  Start()
    {
        RenderSettings.flareStrength = 0.2f;
    }
}
```

Additional resources: [LensFlare component](../Manual/class-LensFlare.md).
