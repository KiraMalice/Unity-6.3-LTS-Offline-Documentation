---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRenderer.GetMeshes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRenderer.GetMeshes.html"
source_sha256: 9cc9121a145550dab43d24b274015ba00bc845645dcaa589a9240262ff2be5c1
---

# [ParticleSystemRenderer](ParticleSystemRenderer.md).GetMeshes

## Declaration

```csharp
public int GetMeshes(out Mesh[] meshes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| meshes | An array this function populates with the list of Meshes the ParticleSystemRenderer uses for particle Mesh selection. If the array is smaller than the number of Meshes, this function cannot populate it with every Mesh. If the array is larger than the number of Meshes, this function ignores indices greater than the number of Meshes. Use [ParticleSystemRenderer.meshCount](ParticleSystemRenderer-meshCount.md) to get the number of Meshes the ParticleSystemRenderer has. |

### Returns

**int**
The number of Meshes this function wrote to the destination array.

### Description

Gets the array of Meshes to use when selecting particle meshes.

Additional resources: [ParticleSystemRenderer.renderMode](ParticleSystemRenderer-renderMode.md).
