---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderParams.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderParams.html"
source_sha256: 2bf45212f7cb93e6f0fb80f204642c9ae8328bdb377ecb173c940b1e8ba2d213
---

# RenderParams

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Rendering parameters used by various rendering functions.

This struct defines common parameters shared across various rendering functions.  
  
Additional resources: [Graphics.RenderMesh](Graphics.RenderMesh.md), [Graphics.RenderMeshInstanced](Graphics.RenderMeshInstanced.md), [Graphics.RenderMeshIndirect](Graphics.RenderMeshIndirect.md), [Graphics.RenderMeshPrimitives](Graphics.RenderMeshPrimitives.md), [Graphics.RenderPrimitives](Graphics.RenderPrimitives.md), [Graphics.RenderPrimitivesIndexed](Graphics.RenderPrimitivesIndexed.md), [Graphics.RenderPrimitivesIndirect](Graphics.RenderPrimitivesIndirect.md), [Graphics.RenderPrimitivesIndexedIndirect](Graphics.RenderPrimitivesIndexedIndirect.md).

### Properties

| Property | Description |
| --- | --- |
| [camera](RenderParams-camera.md) | The camera used for rendering. If set to null (default) renders for all cameras. |
| [entityId](RenderParams-entityId.md) | The EntityId of the GameObject that issues the draw. Provide an EntityId to make a rendered GameObject pickable in the scene view when you click on it. The default value is EntityId.None, which means that you can't pick or outline the procedural GameObject in the scene view. |
| [forceMeshLod](RenderParams-forceMeshLod.md) | Force Unity to use a specific Mesh LOD if the mesh has Mesh LODs. |
| [layer](RenderParams-layer.md) | Layer used for rendering. Layer to use. |
| [lightProbeProxyVolume](RenderParams-lightProbeProxyVolume.md) | Light Probe Proxy Volume (LPPV) used for rendering. |
| [lightProbeUsage](RenderParams-lightProbeUsage.md) | The type of light probe usage. |
| [material](RenderParams-material.md) | Material used for rendering. |
| [matProps](RenderParams-matProps.md) | Material properties used for rendering. |
| [meshLodSelectionBias](RenderParams-meshLodSelectionBias.md) | Bias to add to the calculated value when selecting a Mesh LOD level. |
| [motionVectorMode](RenderParams-motionVectorMode.md) | Motion vector mode used for rendering. |
| [overrideSceneCullingMask](RenderParams-overrideSceneCullingMask.md) | Uses the RenderParams.sceneCullingMask property to specify a custom SceneCullingMasks. This property is only available in the Editor, you can still access it in a Player but it'll be ignored. |
| [receiveShadows](RenderParams-receiveShadows.md) | Descripes if the rendered geometry should receive shadows. |
| [reflectionProbeUsage](RenderParams-reflectionProbeUsage.md) | The type of reflection probe used for rendering. |
| [rendererPriority](RenderParams-rendererPriority.md) | Renderer priority. |
| [renderingLayerMask](RenderParams-renderingLayerMask.md) | Renderer layer mask used for rendering. |
| [sceneCullingMask](RenderParams-sceneCullingMask.md) | Overrides the scene culling mask for the rendered object. This can help you control prefab stage visibility or entities sub-scene visibiliy. This property is only available in the Editor, you can still access it in a Player but it'll be ignored.. |
| [shadowCastingMode](RenderParams-shadowCastingMode.md) | Describes if geometry should cast shadows. |
| [worldBounds](RenderParams-worldBounds.md) | Defines world space bounds for the geometry. Used to cull and sort the rendered geometry. |

### Constructors

| Constructor | Description |
| --- | --- |
| [RenderParams](RenderParams-ctor.md) | Constructor. |
