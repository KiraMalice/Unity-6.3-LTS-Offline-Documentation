---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawCommandIndirect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawCommandIndirect.html"
source_sha256: 1fbfbb48b1f79744dc79123f4f89fb95d1b3ff13ab30fd8ed259af550588a523
---

# BatchDrawCommandIndirect

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents an indirect draw command for a [BatchRendererGroup](Rendering.BatchRendererGroup.md).

This type of draw command has a reference to both a material and a mesh.
The actual draw data to be used is passed by the GPU in the buffer set up as the indirectArgsBufferHandle.

### Properties

| Property | Description |
| --- | --- |
| [batchID](Rendering.BatchDrawCommandIndirect-batchID.md) | The batch ID that this draw command uses. Determines the metadata values that are available to a shader. |
| [flags](Rendering.BatchDrawCommandIndirect-flags.md) | Specifies rendering options for the draw command. |
| [indirectArgsBufferHandle](Rendering.BatchDrawCommandIndirect-indirectArgsBufferHandle.md) | GraphicsBufferHandle of the GraphicsBuffer from which the indirect draw command will be read. |
| [indirectArgsBufferOffset](Rendering.BatchDrawCommandIndirect-indirectArgsBufferOffset.md) | Offset in bytes from which the indirect draw command will be read. |
| [lightmapIndex](Rendering.BatchDrawCommandIndirect-lightmapIndex.md) | The index of the baked lightmap used in this draw command. If lightmap texture arrays are enabled, this value is always -1 (0xFFFF). |
| [materialID](Rendering.BatchDrawCommandIndirect-materialID.md) | Identifies which Material to use to render the instances in this draw command. |
| [meshID](Rendering.BatchDrawCommandIndirect-meshID.md) | Identifies which Mesh to use to render the instances in this draw command. |
| [sortingPosition](Rendering.BatchDrawCommandIndirect-sortingPosition.md) | Together with BatchDrawCommand.flags, this specifies how to depth sort the instances in this draw command. |
| [splitVisibilityMask](Rendering.BatchDrawCommandIndirect-splitVisibilityMask.md) | Indicates which splits that the draw command is visible in. |
| [topology](Rendering.BatchDrawCommandIndirect-topology.md) | The primitive topology to use when executing the draw command. |
| [visibleInstancesBufferHandle](Rendering.BatchDrawCommandIndirect-visibleInstancesBufferHandle.md) | Handle of the GraphicsBuffer from which the draw command will read visible instance index. |
| [visibleInstancesBufferWindowOffset](Rendering.BatchDrawCommandIndirect-visibleInstancesBufferWindowOffset.md) | Offset of the visible instances buffer that will be bound as element zero. |
| [visibleInstancesBufferWindowSizeBytes](Rendering.BatchDrawCommandIndirect-visibleInstancesBufferWindowSizeBytes.md) | Amount of data in the buffer to be bound, starting from the visibleInstancesBufferWindowOffset value. |
| [visibleOffset](Rendering.BatchDrawCommandIndirect-visibleOffset.md) | The index of the element in BatchCullingOutputDrawCommands.visibleInstances that matches the first instance in this draw command. |
