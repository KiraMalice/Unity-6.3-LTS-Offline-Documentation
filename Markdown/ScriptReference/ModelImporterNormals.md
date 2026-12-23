---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterNormals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterNormals.html"
source_sha256: 0a2b2b3664d90f7c0207648d6d6ac6b94620e04abd6477cfef43766b2471c602
---

# ModelImporterNormals

enumeration

## Declaration

```csharp

```

### Description

Normal generation options for [ModelImporter](ModelImporter.md).

Normals can either be imported from the Model file (default), calculated by Unity, or not included in the imported Mesh at all. Vertex normals are most often used for real-time lighting.  
  
Additional resources: [ModelImporter.importNormals](ModelImporter-importNormals.md), ModelImporter.importBlendshapeNormals, [ModelImporterTangents](ModelImporterTangents.md), [Mesh.normals](Mesh-normals.md).

### Properties

| Property | Description |
| --- | --- |
| [Import](ModelImporterNormals.Import.md) | Import vertex normals from model file (default). |
| [Calculate](ModelImporterNormals.Calculate.md) | Calculate vertex normals. |
| [None](ModelImporterNormals.None.md) | Do not import vertex normals. |
