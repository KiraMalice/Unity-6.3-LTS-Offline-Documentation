---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MeshGenerationContext.GetTempMeshAllocator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MeshGenerationContext.GetTempMeshAllocator.html"
source_sha256: d279c164dfa378348d49d957df5ac1e815997270aa4c06b409108f5dd3683add
---

# [MeshGenerationContext](UIElements.MeshGenerationContext.md).GetTempMeshAllocator

## Declaration

```csharp
public void GetTempMeshAllocator(out UIElements.TempMeshAllocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The allocator. |

### Description

Returns an allocator that can be used to safely allocate temporary meshes from the job system. The meshes
have the same scope as those allocated by AllocateTempMesh.
