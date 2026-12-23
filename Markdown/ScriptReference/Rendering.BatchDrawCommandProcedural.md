---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawCommandProcedural.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawCommandProcedural.html"
source_sha256: 087f6bf27c752c5494d1451e7fa13d99566d37a88f5e5be442f8fab96d13a629
---

# BatchDrawCommandProcedural

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents a procedural draw command for a [BatchRendererGroup](Rendering.BatchRendererGroup.md).

This type of draw command has a reference to a material, but all vertex data is fetched procedurally by the shader.

### Properties

| Property | Description |
| --- | --- |
| [baseVertex](Rendering.BatchDrawCommandProcedural-baseVertex.md) | Base vertex |
| [batchID](Rendering.BatchDrawCommandProcedural-batchID.md) | The batch ID that this draw command uses. Determines the metadata values that are available to a shader. |
| [elementCount](Rendering.BatchDrawCommandProcedural-elementCount.md) | Number of elements (indices or vertices) to draw |
| [flags](Rendering.BatchDrawCommandProcedural-flags.md) | Specifies rendering options for the draw command. |
| [indexBufferHandle](Rendering.BatchDrawCommandProcedural-indexBufferHandle.md) | Handle of an index buffer to use for indexed drawing. |
| [indexOffsetBytes](Rendering.BatchDrawCommandProcedural-indexOffsetBytes.md) | Offset into the index buffer where indices will be read from, when issuing indexed draws. |
| [lightmapIndex](Rendering.BatchDrawCommandProcedural-lightmapIndex.md) | The index of the baked lightmap used in this draw command. If lightmap texture arrays are enabled, this value is always -1 (0xFFFF). |
| [materialID](Rendering.BatchDrawCommandProcedural-materialID.md) | Identifies which Material to use to render the instances in this draw command. |
| [sortingPosition](Rendering.BatchDrawCommandProcedural-sortingPosition.md) | Together with BatchDrawCommand.flags, this specifies how to depth sort the instances in this draw command. |
| [splitVisibilityMask](Rendering.BatchDrawCommandProcedural-splitVisibilityMask.md) | Indicates which splits that the draw command is visible in. |
| [topology](Rendering.BatchDrawCommandProcedural-topology.md) | The primitive topology to use when executing the draw command. |
| [visibleCount](Rendering.BatchDrawCommandProcedural-visibleCount.md) | The number of instances to draw with this draw command. This must be a value greater than 1. |
| [visibleOffset](Rendering.BatchDrawCommandProcedural-visibleOffset.md) | The index of the element in BatchCullingOutputDrawCommands.visibleInstances that matches the first instance in this draw command. |
