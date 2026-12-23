---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ImportAssetOptions.ForceSynchronousImport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ImportAssetOptions.ForceSynchronousImport.html"
source_sha256: cd0ab5553fd23ca937aee3eeb3c74a904eb6d3e78221d65960d350b6de8011d6
---

# [ImportAssetOptions](ImportAssetOptions.md).ForceSynchronousImport

## Declaration

```csharp

```

### Description

Import all assets synchronously.

By default some assets can be imported asynchronously (e.g. scripts can be compiled in the background).
In some cases all importing needs to be synchronous; use this flag then. For example, when importing
a scripts + prefabs, scripts have to be fully compiled before Prefab is serialized, otherwise
it might get old variables.  
  
Additional resources: [AssetDatabase.ImportAsset](AssetDatabase.ImportAsset.md), [AssetDatabase.Refresh](AssetDatabase.Refresh.md).
