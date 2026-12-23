---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.MeshInfo.ChangeState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.MeshInfo.ChangeState.html"
source_sha256: f53614fb135950bbb1cc5f9d5781fac07d255c0f7dbbc7eb43f11a38366da148
---

# [MeshInfo](XR.MeshInfo.md).ChangeState

## Declaration

```csharp
public XR.MeshChangeState ChangeState;
```

### Description

The change state (e.g., Added, Removed) of the tracked mesh.

The `ChangeState` is relative to the last call to [XRMeshSubsystem.TryGetMeshInfos](XR.XRMeshSubsystem.TryGetMeshInfos.md). For example, a value of [MeshChangeState.Added](XR.MeshChangeState.Added.md) indicates the mesh has been added since the last call to `TryGetMeshInfos`.
