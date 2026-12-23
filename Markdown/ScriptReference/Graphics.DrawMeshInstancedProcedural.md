---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Graphics.DrawMeshInstancedProcedural.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Graphics.DrawMeshInstancedProcedural.html"
source_sha256: 63062f75c4f45390ca59e64744ef27b4515248048078f1722e1e18458be96c31
---

# [Graphics](Graphics.md).DrawMeshInstancedProcedural

## Declaration

```csharp
public static void DrawMeshInstancedProcedural(Mesh mesh,
int submeshIndex,
Material material,
Bounds bounds,
int count,
MaterialPropertyBlock properties,
Rendering.ShadowCastingMode castShadows,
bool receiveShadows,
int layer,
Camera camera,
Rendering.LightProbeUsage lightProbeUsage,
LightProbeProxyVolume lightProbeProxyVolume);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mesh | The [Mesh](Mesh.md) to draw. |
| submeshIndex | Which subset of the mesh to draw. This applies only to meshes that are composed of several materials. |
| material | [Material](Material.md) to use. |
| bounds | The bounding volume surrounding the instances you intend to draw. |
| count | The number of instances to be drawn. |
| properties | Additional material properties to apply. See [MaterialPropertyBlock](MaterialPropertyBlock.md). |
| castShadows | Determines whether the Meshes should cast shadows. |
| receiveShadows | Determines whether the Meshes should receive shadows. |
| layer | [Layer](../Manual/Layers.md) to use. |
| camera | If `null` (default), the mesh will be drawn in all cameras. Otherwise it will be drawn in the given Camera only. |
| lightProbeUsage | [LightProbeUsage](Rendering.LightProbeUsage.md) for the instances. |

### Description

This function is now obsolete. Use [Graphics.RenderMeshPrimitives](Graphics.RenderMeshPrimitives.md) instead. Draws the same mesh multiple times using GPU instancing.
This is similar to [Graphics.DrawMeshInstancedIndirect](Graphics.DrawMeshInstancedIndirect.md), except that when the instance count is known from script, it can be supplied directly using this method, rather than via a ComputeBuffer.

To render the instances with light probes, provide the light probe data via the MaterialPropertyBlock and specify `lightProbeUsage` with [LightProbeUsage.CustomProvided](Rendering.LightProbeUsage.CustomProvided.md). Check [LightProbes.CalculateInterpolatedLightAndOcclusionProbes](LightProbes.CalculateInterpolatedLightAndOcclusionProbes.md) for the details. Additional resources: [Graphics.RenderMeshPrimitives](Graphics.RenderMeshPrimitives.md).
