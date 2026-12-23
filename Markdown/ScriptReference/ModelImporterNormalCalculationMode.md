---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterNormalCalculationMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterNormalCalculationMode.html"
source_sha256: 1b59c29cf2ce0213a879d6a0a0db4cf70e2c49b0d18b216bed642024ad43434a
---

# ModelImporterNormalCalculationMode

enumeration

## Declaration

```csharp

```

### Description

Normal generation options for [ModelImporter](ModelImporter.md).

Normals can be calculated by Unity using several methods. They can be either unweighted or weighted by area, angle or both.  
  
Additional resources: ModelImporter.normalImportMode.

### Properties

| Property | Description |
| --- | --- |
| [Unweighted\_Legacy](ModelImporterNormalCalculationMode.Unweighted_Legacy.md) | The normals are unweighted. This option uses the legacy algorithm for handling hard edges. |
| [Unweighted](ModelImporterNormalCalculationMode.Unweighted.md) | The normals are not weighted. |
| [AreaWeighted](ModelImporterNormalCalculationMode.AreaWeighted.md) | The normals are weighted by the face area. |
| [AngleWeighted](ModelImporterNormalCalculationMode.AngleWeighted.md) | The normals are weighted by the vertex angle on each face. |
| [AreaAndAngleWeighted](ModelImporterNormalCalculationMode.AreaAndAngleWeighted.md) | The normals are weighted by both the face area and the vertex angle on each face. |
