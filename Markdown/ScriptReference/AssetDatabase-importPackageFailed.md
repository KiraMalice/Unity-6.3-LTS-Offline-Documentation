---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase-importPackageFailed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase-importPackageFailed.html"
source_sha256: 6af6325268a3e69ff2e3a0362c2ca8e096a64e38f8d5ffad7b98257556106c0e
---

# [AssetDatabase](AssetDatabase.md).importPackageFailed

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Name of package. |

### Description

Callback raised whenever a package import failed.

Includes an error message to give a reason for the failure.

```csharp
using UnityEditor;
using UnityEngine;

[InitializeOnLoad]
public class AssetDatabaseExamples
{
    static AssetDatabaseExamples()
    {
        AssetDatabase.importPackageStarted += OnImportPackageStarted;
        AssetDatabase.importPackageCompleted += OnImportPackageCompleted;
        AssetDatabase.importPackageFailed += OnImportPackageFailed;
        AssetDatabase.importPackageCancelled += OnImportPackageCancelled;
    }

    private static void OnImportPackageCancelled(string packageName)
    {
        Debug.Log($"Cancelled the import of package: {packageName}");
    }

    private static void OnImportPackageCompleted(string packagename)
    {
        Debug.Log($"Imported package: {packagename}");
    }

    private static void OnImportPackageFailed(string packagename, string errormessage)
    {
        Debug.Log($"Failed importing package: {packagename} with error: {errormessage}");
    }

    private static void OnImportPackageStarted(string packagename)
    {
        Debug.Log($"Started importing package: {packagename}");
    }
}
```
