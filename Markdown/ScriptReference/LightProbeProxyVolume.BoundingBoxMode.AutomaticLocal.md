---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightProbeProxyVolume.BoundingBoxMode.AutomaticLocal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightProbeProxyVolume.BoundingBoxMode.AutomaticLocal.html"
source_sha256: b400a778ad119009d2b46371d1fa02a9ae434050723e4f6c1db30deeaee3b30c
---

# [LightProbeProxyVolume.BoundingBoxMode](LightProbeProxyVolume.BoundingBoxMode.md).AutomaticLocal

[Switch to Manual](../Manual/class-LightProbeProxyVolume.md "Go to LightProbeProxyVolume Component in the Manual")

## Declaration

```csharp

```

### Description

The bounding box encloses the current Renderer and all the relevant Renderers down the hierarchy, in local space.

Only Renderers that have the **Light Probes** property set to **Use Proxy Volume** are taken into account. The interpolated Light Probe positions are generated in the local-space of the Renderer inside the resulting bounding box. If a Renderer component isn’t attached to the GameObject, a default bounding box is generated.
