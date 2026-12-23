---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-searchTexturesGlobally.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-searchTexturesGlobally.html"
source_sha256: b57427b3c175750ba5add5fa992592cc352d15ff9597b71f0077f7d7676c4c36
---

# [ModelImporter](ModelImporter.md).searchTexturesGlobally

## Declaration

```csharp
public bool searchTexturesGlobally;
```

### Description

Controls whether the importer searches the entire project for textures.

Legacy behavior. When enabled, the importer performs a project-wide search for textures if they are not found near the model file. This can produce non-deterministic results when multiple textures share the same name.  
  
When disabled (the default for newly imported assets), the importer only looks for textures in subfolders called `Textures` within the same folder as the model or in parent folders.  
  
Existing assets imported with previous versions of Unity retain this as enabled for backward compatibility.  
  
Additional resources: [materialImportMode](ModelImporter-materialImportMode.md), [materialSearch](ModelImporter-materialSearch.md).
