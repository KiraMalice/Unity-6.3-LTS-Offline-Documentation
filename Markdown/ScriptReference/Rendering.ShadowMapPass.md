---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadowMapPass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadowMapPass.html"
source_sha256: ed0d33df2bed89862721909ca2d379587c643e7d16f18d56031f0e188fece23b
---

# ShadowMapPass

enumeration

## Declaration

```csharp

```

### Description

Allows precise control over which shadow map passes to execute [CommandBuffer](Rendering.CommandBuffer.md) objects attached using [Light.AddCommandBuffer](Light.AddCommandBuffer.md).

These flags only take effect when used with Rendering.LightEvent/BeforeShadowMapPass or Rendering.LightEvent/AfterShadowMapPass.

### Properties

| Property | Description |
| --- | --- |
| [PointlightPositiveX](Rendering.ShadowMapPass.PointlightPositiveX.md) | +X point light shadow cubemap face. |
| [PointlightNegativeX](Rendering.ShadowMapPass.PointlightNegativeX.md) | -X point light shadow cubemap face. |
| [PointlightPositiveY](Rendering.ShadowMapPass.PointlightPositiveY.md) | +Y point light shadow cubemap face. |
| [PointlightNegativeY](Rendering.ShadowMapPass.PointlightNegativeY.md) | -Y point light shadow cubemap face. |
| [PointlightPositiveZ](Rendering.ShadowMapPass.PointlightPositiveZ.md) | +Z point light shadow cubemap face. |
| [PointlightNegativeZ](Rendering.ShadowMapPass.PointlightNegativeZ.md) | -Z point light shadow cubemap face. |
| [DirectionalCascade0](Rendering.ShadowMapPass.DirectionalCascade0.md) | First directional shadow map cascade. |
| [DirectionalCascade1](Rendering.ShadowMapPass.DirectionalCascade1.md) | Second directional shadow map cascade. |
| [DirectionalCascade2](Rendering.ShadowMapPass.DirectionalCascade2.md) | Third directional shadow map cascade. |
| [DirectionalCascade3](Rendering.ShadowMapPass.DirectionalCascade3.md) | Fourth directional shadow map cascade. |
| [Spotlight](Rendering.ShadowMapPass.Spotlight.md) | Spot light shadow pass. |
| [AreaLight](Rendering.ShadowMapPass.AreaLight.md) | Area light shadow pass. |
| [Pointlight](Rendering.ShadowMapPass.Pointlight.md) | All point light shadow passes. |
| [Directional](Rendering.ShadowMapPass.Directional.md) | All directional shadow map passes. |
| [All](Rendering.ShadowMapPass.All.md) | All shadow map passes. |
