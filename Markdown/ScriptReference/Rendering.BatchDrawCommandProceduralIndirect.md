---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawCommandProceduralIndirect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawCommandProceduralIndirect.html"
source_sha256: b09574eac565d217033ee7486d7497a47191a74fb0590da53fcf272b16574529
---

# BatchDrawCommandProceduralIndirect

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents a procedural indirect draw command for a [BatchRendererGroup](Rendering.BatchRendererGroup.md).

This type of draw command has a reference to a material, but all vertex data is fetched procedurally by the shader.
The actual draw data to be used is passed by the GPU in the buffer set up as the indirectArgsBufferHandle.

### Properties

| Property | Description |
| --- | --- |
| [batchID](Rendering.BatchDrawCommandProceduralIndirect-batchID.md) | The batch ID that this draw command uses. Determines the metadata values that are available to a shader. |
| [flags](Rendering.BatchDrawCommandProceduralIndirect-flags.md) | Specifies rendering options for the draw command. |
| [indexBufferHandle](Rendering.BatchDrawCommandProceduralIndirect-indexBufferHandle.md) | Handle of an index buffer to use for indexed drawing. |
| [indirectArgsBufferHandle](Rendering.BatchDrawCommandProceduralIndirect-indirectArgsBufferHandle.md) | GraphicsBufferHandle of the GraphicsBuffer from which the indirect draw command will be read. |
| [indirectArgsBufferOffset](Rendering.BatchDrawCommandProceduralIndirect-indirectArgsBufferOffset.md) | Offset in bytes from which the indirect draw command will be read. |
| [lightmapIndex](Rendering.BatchDrawCommandProceduralIndirect-lightmapIndex.md) | The index of the baked lightmap used in this draw command. If lightmap texture arrays are enabled, this value is always -1 (0xFFFF). |
| [materialID](Rendering.BatchDrawCommandProceduralIndirect-materialID.md) | Identifies which Material to use to render the instances in this draw command. |
| [sortingPosition](Rendering.BatchDrawCommandProceduralIndirect-sortingPosition.md) | Together with BatchDrawCommand.flags, this specifies how to depth sort the instances in this draw command. |
| [splitVisibilityMask](Rendering.BatchDrawCommandProceduralIndirect-splitVisibilityMask.md) | Indicates which splits that the draw command is visible in. |
| [topology](Rendering.BatchDrawCommandProceduralIndirect-topology.md) | The primitive topology to use when executing the draw command. |
| [visibleInstancesBufferHandle](Rendering.BatchDrawCommandProceduralIndirect-visibleInstancesBufferHandle.md) | Handle of the GraphicsBuffer from which the draw command will read visible instance index. |
| [visibleInstancesBufferWindowOffset](Rendering.BatchDrawCommandProceduralIndirect-visibleInstancesBufferWindowOffset.md) | Offset of the visible instances buffer that will be bound as element zero. |
| [visibleInstancesBufferWindowSizeBytes](Rendering.BatchDrawCommandProceduralIndirect-visibleInstancesBufferWindowSizeBytes.md) | Amount of data in the buffer to be bound, starting from the visibleInstancesBufferWindowOffset value. |
| [visibleOffset](Rendering.BatchDrawCommandProceduralIndirect-visibleOffset.md) | The index of the element in BatchCullingOutputDrawCommands.visibleInstances that matches the first instance in this draw command. |
