---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-optimizeMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-optimizeMesh.html"
source_sha256: 3602f57391e2d9b5b9800db139fc82428da8da1387b1d371fbd6f80418f2d6f9
---

**Method group is Obsolete**

# [ModelImporter](ModelImporter.md).optimizeMesh

## Declaration

```csharp
Obsolete 

public bool optimizeMesh;
```

### Description

Vertex optimization setting.

The vertices and indices will be reordered for better GPU performance.
Techniques that require strict vertex ordering like mesh morphing or special particle mesh emitter effects should have this option disabled.
