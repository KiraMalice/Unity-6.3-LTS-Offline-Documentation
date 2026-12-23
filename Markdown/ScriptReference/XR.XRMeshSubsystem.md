---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRMeshSubsystem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRMeshSubsystem.html"
source_sha256: 1eb9a878054b30f33835d01361a02a24ac0b64127a269d92bdf867928e99e7f5
---

# XRMeshSubsystem

class in
UnityEngine.XR

/

Inherits from:[IntegratedSubsystem](IntegratedSubsystem.md)

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

Allows external systems to provide dynamic meshes to Unity.

The XRMeshSubsystem enables external systems to provide dynamic meshes to Unity. The meshes are processed on background threads, including physics baking, so as not to block the main thread during execution. This is useful for that provide dynamic meshes during runtime, such as spatially-aware AR devices.

### Properties

| Property | Description |
| --- | --- |
| [meshDensity](XR.XRMeshSubsystem-meshDensity.md) | Call this function to request a change in the density of the generated Meshes. Unity gives the density level as a value within the range 0.0 to 1.0 and the provider determines how to map that value to their implementation. Setting this value does not guarantee an immediate change in the density of any currently created Mesh and may only change the density for new or updated Meshes. |

### Public Methods

| Method | Description |
| --- | --- |
| [GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md) | Requests the generation of the Mesh with MeshId meshId. Unity calls onMeshGenerationComplete when generation finishes. |
| [GetUpdatedMeshTransforms](XR.XRMeshSubsystem.GetUpdatedMeshTransforms.md) | Gets the updated mesh transforms. |
| [SetBoundingVolume](XR.XRMeshSubsystem.SetBoundingVolume.md) | Set the bounding volume to restrict the space in which Unity generates and tracks Meshes.The bounding volume is an Axis Aligned Bounding Box (AABB) centered at the origin and extends in each dimension as defined in extents.The units of measurement depend on the provider. |
| [TryGetMeshInfos](XR.XRMeshSubsystem.TryGetMeshInfos.md) | Gets information about every Mesh the system currently tracks. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [running](IntegratedSubsystem-running.md) | Whether or not the subsystem is running. |

### Public Methods

| Method | Description |
| --- | --- |
| [Destroy](IntegratedSubsystem.Destroy.md) | Destroys this instance of a subsystem. |
| [Start](IntegratedSubsystem.Start.md) | Starts an instance of a subsystem. |
| [Stop](IntegratedSubsystem.Stop.md) | Stops an instance of a subsystem. |
