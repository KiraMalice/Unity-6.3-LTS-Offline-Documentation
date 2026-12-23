---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterIndexFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterIndexFormat.html"
source_sha256: 873ffd14342275f403e0a51ba45c1d8f05ddfe9cff1a714a72995470db055c00
---

# ModelImporterIndexFormat

enumeration

## Declaration

```csharp

```

### Description

Format of the imported mesh index buffer data.

Index buffer can either be 16 bit (supports up to 65535 vertices in a mesh), or 32 bit (supports up to 4 billion vertices).
Default behavior is [ModelImporterIndexFormat.Auto](ModelImporterIndexFormat.Auto.md), which picks the format based on vertex count in the mesh.  
  
Additional resources: [ModelImporter.indexFormat](ModelImporter-indexFormat.md), [Mesh.indexFormat](Mesh-indexFormat.md).

### Properties

| Property | Description |
| --- | --- |
| [Auto](ModelImporterIndexFormat.Auto.md) | Use 16 or 32 bit index buffer depending on mesh size. |
| [UInt16](ModelImporterIndexFormat.UInt16.md) | Use 16 bit index buffer. |
| [UInt32](ModelImporterIndexFormat.UInt32.md) | Use 32 bit index buffer. |
