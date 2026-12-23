---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.UploadMeshData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.UploadMeshData.html"
source_sha256: 77ff1d771a02ab6e3260b471e9926bf1641576eeb23bcde97ad23e3a37ab880a
---

# [Mesh](Mesh.md).UploadMeshData

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void UploadMeshData(bool markNoLongerReadable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| markNoLongerReadable | Frees up system memory copy of mesh data when set to `true`. |

### Description

Upload previously done Mesh modifications to the graphics API.

When creating or modifying a Mesh from code (using [vertices](Mesh-vertices.md), [normals](Mesh-normals.md), [triangles](Mesh-triangles.md) etc. properties), the Mesh data is internally marked as "modified" and is sent to the graphics API next time the Mesh is rendered.  
  
Call UploadMeshData to immediately send the modified data to the graphics API, to avoid a possible problem
later. Passing `true` in a `markNoLongerReadable` argument makes Mesh data not be readable from the script
anymore, and frees up system memory copy of the data.  
  
Additional resources: [vertices](Mesh-vertices.md), [normals](Mesh-normals.md), [triangles](Mesh-triangles.md), [MarkDynamic](Mesh.MarkDynamic.md).
