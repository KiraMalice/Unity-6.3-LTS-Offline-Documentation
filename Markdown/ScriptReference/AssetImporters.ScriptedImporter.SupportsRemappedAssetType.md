---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.ScriptedImporter.SupportsRemappedAssetType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.ScriptedImporter.SupportsRemappedAssetType.html"
source_sha256: 903ea2a9d4e99a12db65afff144ebc0a259d2e8da6a55668558dccd7c1ecfd8d
---

# [ScriptedImporter](AssetImporters.ScriptedImporter.md).SupportsRemappedAssetType

## Declaration

```csharp
public bool SupportsRemappedAssetType(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type of asset to check. |

### Returns

**bool**
Returns true if the importer supports remapping the given type. Otherwise, returns false.

### Description

Override this method if your [ScriptedImporter](AssetImporters.ScriptedImporter.md) supports remapping specific asset types.

A remapped asset must be explicitly handled by the importer. For example, an importer for a file format that supports materials can assign a remapped [Material](Material.md) reference from the external object map directly to the [MeshRenderer](MeshRenderer.md) component.  
  
Additional resources: [AssetImporter.GetExternalObjectMap](AssetImporter.GetExternalObjectMap.md).
