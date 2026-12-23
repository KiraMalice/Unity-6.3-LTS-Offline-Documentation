---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchRendererGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchRendererGroup.html"
source_sha256: dd9f9a545ef4748b247fcf1feb16232b79020e348269307ab7c298289e01b2d6
---

# BatchRendererGroup

class in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A `BatchRendererGroup` is an object that lets you perform customizable high performance rendering.

You can set up batches in advance to set up groups of instances with shared metadata values that describe how to load Material properties. Whenever Unity renders a `BatchRendererGroup`, it invokes the `OnPerformCulling` callback to perform visibility culling and to generate a variable sized list of draw commands that describe how to render the visible parts of the `BatchRendererGroup`. Each draw command instructs Unity to render a group of instances from a given batch with a specific Mesh and Material.

### Static Properties

| Property | Description |
| --- | --- |
| [BufferTarget](Rendering.BatchRendererGroup.BufferTarget.md) | The buffer target BatchRendererGroup.AddBatch accepts for the active graphics API. |

### Constructors

| Constructor | Description |
| --- | --- |
| [BatchRendererGroup](Rendering.BatchRendererGroup-ctor.md) | Constructor for a BatchRendererGroup object. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddBatch](Rendering.BatchRendererGroup.AddBatch.md) | Create a draw command batch that shares a single set of metadata values and a single GraphicsBuffer. |
| [Dispose](Rendering.BatchRendererGroup.Dispose.md) | Deletes a group. |
| [GetRegisteredMaterial](Rendering.BatchRendererGroup.GetRegisteredMaterial.md) | Returns the previously registered Material associated with this MaterialID. |
| [GetRegisteredMesh](Rendering.BatchRendererGroup.GetRegisteredMesh.md) | Returns the previously registered Mesh associated with this MeshID. |
| [GetThreadedBatchContext](Rendering.BatchRendererGroup.GetThreadedBatchContext.md) | Get the thread-safe API for interacting with a BatchRendererGroup from Burst jobs. |
| [RegisterMaterial](Rendering.BatchRendererGroup.RegisterMaterial.md) | Registers a Material in BatchRendererGroup and returns its BatchMaterialID. Each registration of a specific Material increases its number of owners by 1. |
| [RegisterMesh](Rendering.BatchRendererGroup.RegisterMesh.md) | Registers a mesh in BatchRendererGroup and returns its BatchMeshID. Each registration of a specific mesh increases its number of owners by 1. |
| [RemoveBatch](Rendering.BatchRendererGroup.RemoveBatch.md) | Delete a batch that was previously created with AddBatch. |
| [SetBatchBuffer](Rendering.BatchRendererGroup.SetBatchBuffer.md) | Change the GraphicsBuffer associated with the given batch. |
| [SetEnabledViewTypes](Rendering.BatchRendererGroup.SetEnabledViewTypes.md) | Set the combination of BatchCullingViewType for which this BatchRendererGroup should receive an OnPerformCulling callback. |
| [SetErrorMaterial](Rendering.BatchRendererGroup.SetErrorMaterial.md) | Set the error material for the BatchRendererGroup. This material will be used internally by Unity to render the draw commands referring to erroneous shaders. You can also pass 'null' to this method to unset the material. |
| [SetGlobalBounds](Rendering.BatchRendererGroup.SetGlobalBounds.md) | Set the bounds of the BatchRendererGroup. The bounds should encapsulate the render bounds of every object rendered with this BatchRendererGroup. Unity uses these bounds internally for culling. |
| [SetLoadingMaterial](Rendering.BatchRendererGroup.SetLoadingMaterial.md) | Set the loading material for the BatchRendererGroup. |
| [SetPickingMaterial](Rendering.BatchRendererGroup.SetPickingMaterial.md) | Set the material that Unity uses to render object picking data using the draw commands in the Scene view. |
| [UnregisterMaterial](Rendering.BatchRendererGroup.UnregisterMaterial.md) | Unregister the Material ID associated with BatchRendererGroup. Each deregistration of a specific Material reduces its number of owners by 1. |
| [UnregisterMesh](Rendering.BatchRendererGroup.UnregisterMesh.md) | Unregister the mesh ID associated with BatchRendererGroup. Each deregistration of a specific mesh reduces its number of owners by 1. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetConstantBufferMaxWindowSize](Rendering.BatchRendererGroup.GetConstantBufferMaxWindowSize.md) | Defines the maxiumum amount (in bytes) the BatchRendererGroup constant buffer window size is visible from the shader. |
| [GetConstantBufferOffsetAlignment](Rendering.BatchRendererGroup.GetConstantBufferOffsetAlignment.md) |  |

### Delegates

| Delegate | Description |
| --- | --- |
| [OnFinishedCulling](Rendering.BatchRendererGroup.OnFinishedCulling.md) | Finished culling callback function. |
| [OnPerformCulling](Rendering.BatchRendererGroup.OnPerformCulling.md) | Culling callback function. |
