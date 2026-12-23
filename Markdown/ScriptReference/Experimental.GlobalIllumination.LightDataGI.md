---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GlobalIllumination.LightDataGI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GlobalIllumination.LightDataGI.html"
source_sha256: 2ac67c026f6b00e8ffad0c94cb4629bb4171f48c1479c25526a0f2756bc2f42f
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# LightDataGI

struct in
UnityEngine.Experimental.GlobalIllumination

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

The interop structure to pass light information to the light baking backends. There are helper structures for Directional, Point, Spot and Rectangle lights to correctly initialize this structure.

### Properties

| Property | Description |
| --- | --- |
| [color](Experimental.GlobalIllumination.LightDataGI-color.md) | The color of the light. |
| [coneAngle](Experimental.GlobalIllumination.LightDataGI-coneAngle.md) | The cone angle for spot lights. |
| [cookieScale](Experimental.GlobalIllumination.LightDataGI-cookieScale.md) | The uniform scale factor for downscaling cookies during lightmapping. Can be used as an optimization when full resolution cookies are not needed for indirect lighting. |
| [cookieTextureEntityId](Experimental.GlobalIllumination.LightDataGI-cookieTextureEntityId.md) | The cookie texture's entityId projected by the light. |
| [entityId](Experimental.GlobalIllumination.LightDataGI-entityId.md) | The light's entityId. |
| [falloff](Experimental.GlobalIllumination.LightDataGI-falloff.md) | The falloff model to use for baking point and spot lights. |
| [indirectColor](Experimental.GlobalIllumination.LightDataGI-indirectColor.md) | The indirect color of the light. |
| [innerConeAngle](Experimental.GlobalIllumination.LightDataGI-innerConeAngle.md) | The inner cone angle for spot lights. |
| [mode](Experimental.GlobalIllumination.LightDataGI-mode.md) | The lightmap mode for the light. |
| [orientation](Experimental.GlobalIllumination.LightDataGI-orientation.md) | The orientation of the light. |
| [position](Experimental.GlobalIllumination.LightDataGI-position.md) | The position of the light. |
| [range](Experimental.GlobalIllumination.LightDataGI-range.md) | The range of the light. Unused for directional lights. |
| [shadow](Experimental.GlobalIllumination.LightDataGI-shadow.md) | Set to 1 for shadow casting lights, 0 otherwise. |
| [shape0](Experimental.GlobalIllumination.LightDataGI-shape0.md) | The light's sphere radius for point and spot lights, or the width for rectangle lights. |
| [shape1](Experimental.GlobalIllumination.LightDataGI-shape1.md) | The height for rectangle lights. |
| [type](Experimental.GlobalIllumination.LightDataGI-type.md) | The type of the light. |

### Public Methods

| Method | Description |
| --- | --- |
| [Init](Experimental.GlobalIllumination.LightDataGI.Init.md) | Initialize the struct with the parameters from the given light type. |
| [InitNoBake](Experimental.GlobalIllumination.LightDataGI.InitNoBake.md) | Initialize a light so that the baking backends ignore it. |
