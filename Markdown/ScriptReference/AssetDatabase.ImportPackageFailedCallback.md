---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.ImportPackageFailedCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.ImportPackageFailedCallback.html"
source_sha256: 28c835df004c91a539528357c531c9fd30cfda4fb3913cfeea32b8ca88d0f0e3
---

# [AssetDatabase](AssetDatabase.md).ImportPackageFailedCallback

## Declaration

```csharp
public delegate void ImportPackageFailedCallback(string packageName,
string errorMessage);
```

### Parameters

| Parameter | Description |
| --- | --- |
| packageName | Name of the package that raised the callback. |
| errorMessage | Reason for failure. |

### Description

Delegate to be called from [AssetDatabase.ImportPackage](AssetDatabase.ImportPackage.md) callbacks.

ImportPackageCallback is used by [AssetDatabase.importPackageFailed](AssetDatabase-importPackageFailed.md).
