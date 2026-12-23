---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImportContext.GetResultPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImportContext.GetResultPath.html"
source_sha256: 341ecdf1efbb940310b379be81d4046e4107421a1619b18e31d6198b6f0465e4
---

**Method group is Obsolete**

# [AssetImportContext](AssetImporters.AssetImportContext.md).GetResultPath

## Declaration

```csharp
Obsolete 


public string GetResultPath(string extension);
```

### Parameters

| Parameter | Description |
| --- | --- |
| extension | The extension string. |

### Returns

**string**
The path where to store the result for the given extension.

### Description

Returns the path where to store the result of an import for a given extension.

The empty and the "info" extensions are reserved.
