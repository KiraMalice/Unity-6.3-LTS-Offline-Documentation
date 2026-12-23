---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.ImportPackageCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.ImportPackageCallback.html"
source_sha256: ffec7a6484dcd928e9f9d5e8926e1e2d74240eaf78f715f91f5d43f69be6585d
---

# [AssetDatabase](AssetDatabase.md).ImportPackageCallback

## Declaration

```csharp
public delegate void ImportPackageCallback(string packageName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| packageName | Name of the package that raised the callback. |

### Description

Delegate to be called from [AssetDatabase.ImportPackage](AssetDatabase.ImportPackage.md) callbacks.

ImportPackageCallback is used by [AssetDatabase.importPackageStarted](AssetDatabase-importPackageStarted.md), [AssetDatabase.importPackageCompleted](AssetDatabase-importPackageCompleted.md), and [AssetDatabase.importPackageCancelled](AssetDatabase-importPackageCancelled.md).
