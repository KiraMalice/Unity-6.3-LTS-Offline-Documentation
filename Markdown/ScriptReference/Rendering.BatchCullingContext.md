---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingContext.html"
source_sha256: 986051f09a1bebbc3718c81685886278f5b74e22c5f7e9a97e9864c84a82b14c
---

# BatchCullingContext

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Culling context for a batch.

Specifies the data required to perform culling. Additional resources: [OnPerformCulling](Rendering.BatchRendererGroup.OnPerformCulling.md).

### Properties

| Property | Description |
| --- | --- |
| [cullingFlags](Rendering.BatchCullingContext-cullingFlags.md) | Additional culling information for the current context. |
| [cullingLayerMask](Rendering.BatchCullingContext-cullingLayerMask.md) | The cullingLayerMask value of the object from which the culling is invoked. The draw command is discarded by the internal culling if the expression (1 << layer) & cullingLayerMask is false. Using this field is optional, use it for performance or other optimization purposes. |
| [cullingPlanes](Rendering.BatchCullingContext-cullingPlanes.md) | Planes to cull against. |
| [cullingSplits](Rendering.BatchCullingContext-cullingSplits.md) | The array of CullingSplit structs. |
| [localToWorldMatrix](Rendering.BatchCullingContext-localToWorldMatrix.md) | Local to world matrix. |
| [lodParameters](Rendering.BatchCullingContext-lodParameters.md) | Additional resources: LODParameters. |
| [projectionType](Rendering.BatchCullingContext-projectionType.md) | The projection of the view from which the culling is invoked. Usage example: take different culling paths for orthographic vs perspective views. |
| [receiverPlaneCount](Rendering.BatchCullingContext-receiverPlaneCount.md) | The number of receiver planes. |
| [receiverPlaneOffset](Rendering.BatchCullingContext-receiverPlaneOffset.md) | The index of the first receiver plane in the BatchCullingContext.cullingPlanes array. |
| [sceneCullingMask](Rendering.BatchCullingContext-sceneCullingMask.md) | Use this bit mask to discard the draw commands in a particular context. A draw command is not discarded if the expression (1 << layer) & sceneCullingMask is true. This field is typically used when rendering Editor previews. |
| [splitExclusionMask](Rendering.BatchCullingContext-splitExclusionMask.md) | A bitmask that represents the BatchCullingContext.cullingSplits Unity ignores in a BatchDrawCommand struct. |
| [viewID](Rendering.BatchCullingContext-viewID.md) | The ID of the object from which the culling is invoked. Usage example: store culling-related data for each object. |
| [viewType](Rendering.BatchCullingContext-viewType.md) | The type of the view from which the culling is invoked. Usage examples: skip culling, take different culling paths depending on the view type, etc. |
