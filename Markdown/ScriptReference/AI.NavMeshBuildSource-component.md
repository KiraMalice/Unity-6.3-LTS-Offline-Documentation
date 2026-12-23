---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildSource-component.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildSource-component.html"
source_sha256: 9ba8ea99ded3f4e1608855710f68051e0dfa2a23352bf2ac18b50e95d5f96898
---

# [NavMeshBuildSource](AI.NavMeshBuildSource.md).component

## Declaration

```csharp
public Component component;
```

### Description

Points to the owning component - if available, otherwise null.

When build sources are obtained using [NavMeshBuilder.CollectSources](AI.NavMeshBuilder.CollectSources.md), this value typically refers to a mesh or collider component - however for shared meshes it will be null. Additional resources: [MeshFilter.sharedMesh](MeshFilter-sharedMesh.md).
