---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImporterEditor-useAssetDrawPreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImporterEditor-useAssetDrawPreview.html"
source_sha256: 590980c6995e7edecc6e3e4371ca0172a9db31726926bbf4967262f2908f8519
---

# [AssetImporterEditor](AssetImporters.AssetImporterEditor.md).useAssetDrawPreview

## Declaration

```csharp
protected bool useAssetDrawPreview;
```

### Description

Determines if the asset preview is handled by the AssetEditor or the Importer DrawPreview

We usually want to redirect the DrawPreview to the AssetEditor, but there are few cases we don't want that. If you want to use the Importer DrawPreview, then override useAssetDrawPreview to false.
