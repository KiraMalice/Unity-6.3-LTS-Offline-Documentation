---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImportContext.GetObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImportContext.GetObjects.html"
source_sha256: 2a2e87387bd15a938d53b89758f9b0906a630f439e2f184dab9c8768d2090b58
---

# [AssetImportContext](AssetImporters.AssetImportContext.md).GetObjects

## Declaration

```csharp
public void GetObjects(List<Object> objects);
```

### Parameters

| Parameter | Description |
| --- | --- |
| objects | The list of objects to be filled by the context. |

### Description

Gets the list of objects set on the AssetImportContext.

Throws ArgumentNullException, if the list is null.
