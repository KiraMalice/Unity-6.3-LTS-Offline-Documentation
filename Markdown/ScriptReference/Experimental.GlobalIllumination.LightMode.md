---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GlobalIllumination.LightMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GlobalIllumination.LightMode.html"
source_sha256: 24c5d8fed48dd0173198117bff81980eb6e39c6988eed82bad1853866ab546ec
---

# LightMode

enumeration

## Declaration

```csharp

```

### Description

The light mode a light baking backend uses.

A light can be real-time, mixed, baked or unknown. Unknown lights will be ignored by the baking backends.  
  
The example below uses `LightMode` in a delegate to be used with [Lightmapping.SetDelegate](Experimental.GlobalIllumination.Lightmapping.SetDelegate.md). The delegate forces all disc lights in a scene to be baked and all other types of lights to not be baked.

```csharp
using Unity.Collections;
using UnityEngine;
using UnityEngine.Experimental.GlobalIllumination;

internal static class MyLightBakingUtils
{
    public static Lightmapping.RequestLightsDelegate BakeOnlyDiscLightsDelegate = (Light[] requests, NativeArray<LightDataGI> lightsOutput) =>
    {
        LightDataGI lightData = new LightDataGI();

        // Iterate over all lights in the scene
        for (int i = 0; i < requests.Length; i++)
        {
            Light light = requests[i];

            switch (light.type)
            {
                case UnityEngine.LightType.Disc:
                    DiscLight discLight = new DiscLight();
                    LightmapperUtils.Extract(light, ref discLight);
                    discLight.mode = LightMode.Baked;
                    lightData.Init(ref discLight);
                    break;
                case UnityEngine.LightType.Spot:
                case UnityEngine.LightType.Directional:
                case UnityEngine.LightType.Point:
                case UnityEngine.LightType.Rectangle:
                case UnityEngine.LightType.Pyramid:
                case UnityEngine.LightType.Box:
                case UnityEngine.LightType.Tube:
                default:
                    lightData.InitNoBake(light.GetEntityId());
                    break;
            }

            lightsOutput[i] = lightData;
        }
    };
}
```

Additional resources: [LightmapBakeType](LightmapBakeType.md).

### Properties

| Property | Description |
| --- | --- |
| [Realtime](Experimental.GlobalIllumination.LightMode.Realtime.md) | The light is real-time. No contribution will be baked in lightmaps or light probes. |
| [Mixed](Experimental.GlobalIllumination.LightMode.Mixed.md) | The light is mixed. Mixed lights are interpreted based on the global light mode setting in the lighting window. |
| [Baked](Experimental.GlobalIllumination.LightMode.Baked.md) | The light is fully baked and has no real-time component. |
| [Unknown](Experimental.GlobalIllumination.LightMode.Unknown.md) | The light should be ignored by the baking backends. |
