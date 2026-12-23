---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.MeshGenerationResult.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.MeshGenerationResult.html"
source_sha256: 26662fa8a6ce36ae8402cda12720f20a6baa0b656bce19d880514a190d8295d6
---

# MeshGenerationResult

struct in
UnityEngine.XR

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

Contains event information related to a generated mesh.

This struct is used by the [XRMeshSubsystem](XR.XRMeshSubsystem.md) to provide information about the result of [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md).

### Properties

| Property | Description |
| --- | --- |
| [Attributes](XR.MeshGenerationResult.Attributes.md) | The MeshVertexAttributes that were written to the MeshGenerationResult.Mesh. |
| [Mesh](XR.MeshGenerationResult.Mesh.md) | If the generation was successful, data has been written to this Mesh. |
| [MeshCollider](XR.MeshGenerationResult.MeshCollider.md) | If the generation was successful, physics data has been written to this MeshCollider. |
| [MeshId](XR.MeshGenerationResult.MeshId.md) | The MeshId of the tracked mesh that was generated. |
| [Position](XR.MeshGenerationResult.Position.md) | The position associated with the generated mesh relative to the session origin. |
| [Rotation](XR.MeshGenerationResult.Rotation.md) | The rotation associated with the generated mesh relative to the session origin. |
| [Scale](XR.MeshGenerationResult.Scale.md) | The scale associated with the generated mesh relative to the session origin. |
| [Status](XR.MeshGenerationResult.Status.md) | The MeshGenerationStatus of the mesh generation task. |
| [Timestamp](XR.MeshGenerationResult.Timestamp.md) | The timestamp associated with the generated mesh. |
