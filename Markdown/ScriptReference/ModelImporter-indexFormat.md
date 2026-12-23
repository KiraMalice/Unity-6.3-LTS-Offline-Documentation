---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-indexFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-indexFormat.html"
source_sha256: 93aafac256208342a011c6d6de2d1e8fa3a8e0377a8742b693fe49d2889fc4c0
---

# [ModelImporter](ModelImporter.md).indexFormat

## Declaration

```csharp
public ModelImporterIndexFormat indexFormat;
```

### Description

Format of the imported mesh index buffer data.

Index buffer can either be 16 bit (supports up to 65535 vertices in a mesh), or 32 bit (supports up to 4 billion vertices).
Default behavior is [ModelImporterIndexFormat.Auto](ModelImporterIndexFormat.Auto.md), which picks format based on vertex count in the mesh.  
  
Additional resources: [ModelImporterIndexFormat](ModelImporterIndexFormat.md), [Mesh.indexFormat](Mesh-indexFormat.md).
