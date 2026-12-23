---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SkinnedMeshRenderer.BakeMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SkinnedMeshRenderer.BakeMesh.html"
source_sha256: 06887a8e5b38d09ef0197d628f1db23830e6bf51915b16e7adff1732584f45a6
---

# [SkinnedMeshRenderer](SkinnedMeshRenderer.md).BakeMesh

[Switch to Manual](../Manual/class-SkinnedMeshRenderer.md "Go to SkinnedMeshRenderer Component in the Manual")

## Declaration

```csharp
public void BakeMesh(Mesh mesh);
```

## Declaration

```csharp
public void BakeMesh(Mesh mesh,
bool useScale);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mesh | A static mesh that will receive the snapshot of the skinned mesh. |
| useScale | Whether to compensate for the SkinnedMeshRenderer's Transform scale. If true, the baked Mesh is the same size as the original. If false, the baked Mesh matches the scaling of the SkinnedMeshRenderer's Transform component. The default value is false. |

### Description

Creates a snapshot of SkinnedMeshRenderer and stores it in `mesh`.

The vertices are relative to the SkinnedMeshRenderer Transform component.  
This function always compensates for the position and rotation values of the Transform component with the origin of the baked mesh always the same as the origin of the original mesh.  
  
**Notes**:  
The snapshot is still computed even when [updateWhenOffscreen](SkinnedMeshRenderer-updateWhenOffscreen.md) is set to false and the skinned mesh object is currently offscreen.  
When this function is called the skinning process will always take place on the CPU, regardless of the [GPU Skinning](PlayerSettings-gpuSkinning.md) setting.
