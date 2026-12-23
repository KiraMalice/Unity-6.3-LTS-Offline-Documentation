---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.MeshTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.MeshTransform.html"
source_sha256: 886be11a3ad5c72c755557f55b35ba5707cc5f1da3eb408cbce97f8b387ec888
---

# MeshTransform

struct in
UnityEngine.XR

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

Contains transform information related to a tracked mesh.

This struct is used by the [XRMeshSubsystem](XR.XRMeshSubsystem.md) to communication information about a mesh's transform.  
  
 Additional resources: [XRMeshSubsystem.GetUpdatedMeshTransforms](XR.XRMeshSubsystem.GetUpdatedMeshTransforms.md)

### Properties

| Property | Description |
| --- | --- |
| [MeshId](XR.MeshTransform.MeshId.md) | The session-unique identifier of the tracked mesh. |
| [Position](XR.MeshTransform.Position.md) | The position of the mesh, relative to the session origin. |
| [Rotation](XR.MeshTransform.Rotation.md) | The rotation of the mesh, relative to the session origin. |
| [Scale](XR.MeshTransform.Scale.md) | The scale of the mesh, relative to the session origin. |
| [Timestamp](XR.MeshTransform.Timestamp.md) | The timestamp associated with this transform. |

### Constructors

| Constructor | Description |
| --- | --- |
| [MeshTransform](XR.MeshTransform-ctor.md) | Creates a new MeshTransform. |
