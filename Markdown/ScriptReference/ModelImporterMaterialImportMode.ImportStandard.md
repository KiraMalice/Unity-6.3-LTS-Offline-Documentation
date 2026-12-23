---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterMaterialImportMode.ImportStandard.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterMaterialImportMode.ImportStandard.html"
source_sha256: bc63754455d091f9444b801bde900d3ca264b2ed381c003923a54b815c4e83b3
---

# [ModelImporterMaterialImportMode](ModelImporterMaterialImportMode.md).ImportStandard

## Declaration

```csharp

```

### Description

The model importer imports materials in standard mode using OnPostprocessMaterial callback.

When selected, the model importer generates and populates materials by applying a set of simple default rules.
The ModelImporter will also invoke AssetPostprocessor.OnPostprocessMaterial with each created material.
Note: This is the only option where OnPostprocessMaterial is called.
