---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderSettings-flareFadeSpeed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderSettings-flareFadeSpeed.html"
source_sha256: d5ef2a5f513b8a034c76067a513f12c89bfd2daee314d650112c541501bea29b
---

# [RenderSettings](RenderSettings.md).flareFadeSpeed

## Declaration

```csharp
public static float flareFadeSpeed;
```

### Description

The fade speed of all flares in the Scene.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void  Start()
    {
        RenderSettings.flareFadeSpeed = 0.5f;
    }
}
```

Additional resources: [The Lighting window](../Manual/lighting-window.md), [LensFlare component](../Manual/class-LensFlare.md).
