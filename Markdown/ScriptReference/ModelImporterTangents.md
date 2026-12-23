---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterTangents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterTangents.html"
source_sha256: 50bee2cb2b6460a0b6bfc92620d1b6da9250163817b4d5bbe2e210925656bf71
---

# ModelImporterTangents

enumeration

## Declaration

```csharp

```

### Description

Vertex tangent generation options for [ModelImporter](ModelImporter.md).

Tangentss can either be imported from model file, calculated by Unity using several methods (default is MikkTSpace), or not included into imported mesh at all. Vertex tangents are most often used for normal/bump mapping.  
  
Additional resources: [ModelImporter.importTangents](ModelImporter-importTangents.md), [ModelImporterNormals](ModelImporterNormals.md), [Mesh.tangents](Mesh-tangents.md).

### Properties

| Property | Description |
| --- | --- |
| [Import](ModelImporterTangents.Import.md) | Import vertex tangents from model file. |
| [CalculateLegacy](ModelImporterTangents.CalculateLegacy.md) | Calculate tangents with legacy algorithm. |
| [CalculateLegacyWithSplitTangents](ModelImporterTangents.CalculateLegacyWithSplitTangents.md) | Calculate tangents with legacy algorithm, with splits across UV charts. |
| [CalculateMikk](ModelImporterTangents.CalculateMikk.md) | Calculate tangents using MikkTSpace (default). |
| [None](ModelImporterTangents.None.md) | Do not import vertex tangents. |
