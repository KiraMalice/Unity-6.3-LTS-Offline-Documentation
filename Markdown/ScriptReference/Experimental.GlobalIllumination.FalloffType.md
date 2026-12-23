---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GlobalIllumination.FalloffType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GlobalIllumination.FalloffType.html"
source_sha256: 75abd753130e9d310d2cf7da356f4c1521a52ea1210ae394c8e3553faa61b062
---

# FalloffType

enumeration

## Declaration

```csharp

```

### Description

The falloff models to use for a light baking backend.

A falloff model describes how light intensity diminishes (falls off) with distance from the source.  
  
This enumeration allows SRPs or custom lighting implementations to specify explicitly how lights should behave when processed by the Global Illumination light baking backends.  
  
The example below uses `FalloffType` in a delegate to be used with [Lightmapping.SetDelegate](Experimental.GlobalIllumination.Lightmapping.SetDelegate.md). The delegate forces all disc lights in a scene to be baked with a falloff model of `InverseSquared`.

```csharp
using Unity.Collections;
using UnityEngine;
using UnityEngine.Experimental.GlobalIllumination;

internal static class MyLightBakingUtils
{
    public static Lightmapping.RequestLightsDelegate BakeFalloffInverseSquaredDelegate = (Light[] requests, NativeArray<LightDataGI> lightsOutput) =>
    {
        LightDataGI lightData = new ();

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

            lightData.falloff = FalloffType.InverseSquared;
            lightsOutput[i] = lightData;
        }
    };
}
```

### Properties

| Property | Description |
| --- | --- |
| [InverseSquared](Experimental.GlobalIllumination.FalloffType.InverseSquared.md) | Inverse squared distance falloff model. |
| [InverseSquaredNoRangeAttenuation](Experimental.GlobalIllumination.FalloffType.InverseSquaredNoRangeAttenuation.md) | Inverse squared distance falloff model (without smooth range attenuation). |
| [Linear](Experimental.GlobalIllumination.FalloffType.Linear.md) | Linear falloff model. |
| [Legacy](Experimental.GlobalIllumination.FalloffType.Legacy.md) | Quadratic falloff model. |
| [Undefined](Experimental.GlobalIllumination.FalloffType.Undefined.md) | Falloff model is undefined. |
