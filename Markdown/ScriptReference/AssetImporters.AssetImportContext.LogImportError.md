---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImportContext.LogImportError.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImportContext.LogImportError.html"
source_sha256: a6a2c0e00d88487e4c4d7937594fb99bbdc813cfb68d5249c7546c2833a178c7
---

# [AssetImportContext](AssetImporters.AssetImportContext.md).LogImportError

## Declaration

```csharp
public void LogImportError(string msg,
Object obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| msg | The error message. |
| obj | Optional Object that is targeted by the error. |

### Description

Logs an error message encountered during import.

Use this method to notify the user of a critical issue. This method outputs to the console. Traces in the console are linked to the asset.
