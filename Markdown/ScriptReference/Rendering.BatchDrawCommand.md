---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawCommand.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawCommand.html"
source_sha256: b8a4d81cd34c0c9e4321bc02c7630b74b0a2311a1e049100e608d360b0b56b3b
---

# BatchDrawCommand

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

The Rendering.BatchDrawCommand struct defines instructions for drawing multiple objects in a single instanced draw call. It specifies parameters like meshes, materials, transforms, and shader properties for rendering.

The Rendering.BatchDrawCommand struct helps render large numbers of similar objects by reducing the overhead of individual draw calls.  
  
Use it for custom rendering workflows, especially with BatchRendererGroup, where manual control over GPU draw calls is required. It's common in advanced rendering scenarios, like custom culling or procedural object batches.  
  
Set up a BatchDrawCommand with required properties (mesh, material, transforms) and pass it to BatchRendererGroup.  
  
Additional resources: [BatchRendererGroup](Rendering.BatchRendererGroup.md).

### Properties

| Property | Description |
| --- | --- |
| [activeMeshLod](Rendering.BatchDrawCommand-activeMeshLod.md) | Currently active Mesh LOD. |
| [batchID](Rendering.BatchDrawCommand-batchID.md) | The batch ID that this draw command uses. Determines the metadata values that are available to a shader. |
| [flags](Rendering.BatchDrawCommand-flags.md) | Specifies rendering options for the draw command. |
| [lightmapIndex](Rendering.BatchDrawCommand-lightmapIndex.md) | The index of the baked lightmap used in this draw command. If BatchDrawCommandFlags.UseLegacyLightmapsKeyword is not set, this value is ignored. |
| [materialID](Rendering.BatchDrawCommand-materialID.md) | Identifies which Material to use to render the instances in this draw command. |
| [meshID](Rendering.BatchDrawCommand-meshID.md) | Identifies which Mesh to use to render the instances in this draw command. |
| [sortingPosition](Rendering.BatchDrawCommand-sortingPosition.md) | Together with BatchDrawCommand.flags, this specifies how to depth sort the instances in this draw command. |
| [splitVisibilityMask](Rendering.BatchDrawCommand-splitVisibilityMask.md) | Indicates which splits that the draw command is visible in. |
| [submeshIndex](Rendering.BatchDrawCommand-submeshIndex.md) | Specifies which sub-mesh of the Mesh identified by BatchDrawCommand.meshID to use to render the instances in this draw command. |
| [visibleCount](Rendering.BatchDrawCommand-visibleCount.md) | The number of instances to draw with this draw command. This must be a value greater than 1. |
| [visibleOffset](Rendering.BatchDrawCommand-visibleOffset.md) | The index of the element in BatchCullingOutputDrawCommands.visibleInstances that matches the first instance in this draw command. |
