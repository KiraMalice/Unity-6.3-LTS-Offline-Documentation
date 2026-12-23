---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImportContext.LogImportWarning.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImportContext.LogImportWarning.html"
source_sha256: e4822c3fe66a0f4fd4f6bb75e6792b2934d61b339f5699224d67fe3392754f67
---

# [AssetImportContext](AssetImporters.AssetImportContext.md).LogImportWarning

## Declaration

```csharp
public void LogImportWarning(string msg,
Object obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| msg | The warning message. |
| obj | Optional Object that is targeted by the warning. |

### Description

Logs a warning message encountered during import.

Use this method to warn the user of a non-critical issue. This method outputs to the console. Traces in the console are linked to the asset.
