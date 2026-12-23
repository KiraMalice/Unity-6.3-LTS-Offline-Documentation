---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderSettings-ambientIntensity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderSettings-ambientIntensity.html"
source_sha256: 8115220e21c2d4ed5d62c83971796888ef5c2f9067f4d469fcd132158f4e700f
---

# [RenderSettings](RenderSettings.md).ambientIntensity

## Declaration

```csharp
public static float ambientIntensity;
```

### Description

Multiplier for the ambient light that Unity generates from the skybox.

Unity scales the ambient light only when [RenderSettings.ambientMode](RenderSettings-ambientMode.md) is [AmbientMode.Skybox](Rendering.AmbientMode.Skybox.md) and the scene has a skybox material. Scenes you create while the Editor default behavior mode is set to 2D have no skybox material, so the multiplier has no effect in those scenes. In the other ambient modes, Unity reads the ambient colors directly, so changing this value has no effect.  
  
The following example sets the ambient mode to skybox and then doubles the ambient light the skybox contributes.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    void Start()
    {
        RenderSettings.ambientMode = AmbientMode.Skybox;

        // Change this value to make the skybox lighting brighter or dimmer.
        RenderSettings.ambientIntensity = 2.0f;
    }
}
```
