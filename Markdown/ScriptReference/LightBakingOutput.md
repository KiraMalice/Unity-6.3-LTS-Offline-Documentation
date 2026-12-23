---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightBakingOutput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightBakingOutput.html"
source_sha256: 74e1676dd3520dafd4f5a18c307276300a3403280eb7367eff5c98f4e0259404
---

# LightBakingOutput

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Struct describing the result of a Global Illumination bake for a given light.

The example below demonstrates how you can check the baked status of a light and change its active state.

```csharp
using UnityEngine;
using System.Collections;

public class LightBakingOutputExample : MonoBehaviour
{
    void TurnOffLight(Light light)
    {
        if (light.bakingOutput.isBaked && light.bakingOutput.lightmapBakeType != LightmapBakeType.Realtime)
        {
            Debug.Log("Light got some contribution statically baked, it cannot be turned off at runtime.");
        }
        else
        {
            light.enabled = false;
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [isBaked](LightBakingOutput-isBaked.md) | Is the light contribution already stored in lightmaps and/or lightprobes? |
| [lightmapBakeType](LightBakingOutput-lightmapBakeType.md) | This property describes what part of a light's contribution was baked. |
| [mixedLightingMode](LightBakingOutput-mixedLightingMode.md) | In case of a LightmapBakeType.Mixed light, describes what Mixed mode was used to bake the light, irrelevant otherwise. |
| [occlusionMaskChannel](LightBakingOutput-occlusionMaskChannel.md) | In case of a LightmapBakeType.Mixed light, contains the index of the occlusion mask channel to use if any, otherwise -1. |
| [probeOcclusionLightIndex](LightBakingOutput-probeOcclusionLightIndex.md) | In case of a LightmapBakeType.Mixed light, contains the index of the light as seen from the occlusion probes point of view if any, otherwise -1. |
