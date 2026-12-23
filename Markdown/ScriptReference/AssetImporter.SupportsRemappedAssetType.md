---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporter.SupportsRemappedAssetType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporter.SupportsRemappedAssetType.html"
source_sha256: 6318255dde60a76658e1eacc2b0b4ba0cfb33f4d8df73e6a72ad3a7a64d59d50
---

# [AssetImporter](AssetImporter.md).SupportsRemappedAssetType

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

Checks if the AssetImporter supports remapping the given asset type.
