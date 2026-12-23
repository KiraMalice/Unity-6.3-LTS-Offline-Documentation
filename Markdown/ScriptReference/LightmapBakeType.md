---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightmapBakeType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightmapBakeType.html"
source_sha256: b9d0111d1236a90731c7c28b92f31efa477826ae1d7b6bf9595514509d5f3958
---

# LightmapBakeType

enumeration

## Declaration

```csharp

```

### Description

Enum describing what part of a light contribution can be baked.

The example below creates a Unity Editor menu option ("Tools → Set all lights to Baked") that, when selected, iterates through all active light objects currently present in the scene and sets their bake type to `Baked`. This ensures these lights will be fully precomputed into baked lightmaps, which can improve runtime performance.

```csharp
using UnityEditor;
using UnityEngine;

public class MyMenuPoints
{
    [MenuItem("Tools/Set all lights to Baked")]
    static void SetAllLightsToBaked()
    {
        // Set all active lights in the scene to Baked
        Light[] allLights = Object.FindObjectsByType<Light>(FindObjectsInactive.Exclude, FindObjectsSortMode.None);
        foreach (Light thisLight in allLights)
        {
            thisLight.lightmapBakeType = LightmapBakeType.Baked;
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [Realtime](LightmapBakeType.Realtime.md) | Real-time lights cast run time light and shadows. They can change position, orientation, color, brightness, and many other properties at run time. No lighting gets baked into lightmaps or light probes.. |
| [Baked](LightmapBakeType.Baked.md) | Baked lights cannot move or change in any way during run time. All lighting for static objects gets baked into lightmaps. Lighting and shadows for dynamic objects gets baked into Light Probes. |
| [Mixed](LightmapBakeType.Mixed.md) | Mixed lights allow a mix of real-time and baked lighting, based on the Mixed Lighting Mode used. These lights cannot move, but can change color and intensity at run time. Changes to color and intensity only affect direct lighting as indirect lighting gets baked. If using Subtractive mode, changes to color or intensity are not calculated at run time on static objects. |
