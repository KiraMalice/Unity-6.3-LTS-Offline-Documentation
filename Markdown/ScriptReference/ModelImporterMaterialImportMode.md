---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterMaterialImportMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterMaterialImportMode.html"
source_sha256: 7a77b505be8724c1a96d11eaa5e0d51627d712d063d36036e6239e720a8432ec
---

# ModelImporterMaterialImportMode

enumeration

## Declaration

```csharp

```

### Description

Material import options for [ModelImporter](ModelImporter.md).

Determines the method used to handle materials in the Model Importer.

### Properties

| Property | Description |
| --- | --- |
| [None](ModelImporterMaterialImportMode.None.md) | The model importer does not import materials. |
| [ImportStandard](ModelImporterMaterialImportMode.ImportStandard.md) | The model importer imports materials in standard mode using OnPostprocessMaterial callback. |
| [ImportViaMaterialDescription](ModelImporterMaterialImportMode.ImportViaMaterialDescription.md) | The model importer creates materials using the PreprocessMaterialDescription AssetPostprocessor. |
