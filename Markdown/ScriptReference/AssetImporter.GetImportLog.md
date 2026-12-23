---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporter.GetImportLog.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporter.GetImportLog.html"
source_sha256: b8c47eaffb06a07908d2410afe1d52fdd078bd9e80b467b57fede690b2f6ab80
---

# [AssetImporter](AssetImporter.md).GetImportLog

## Declaration

```csharp
public static AssetImporters.ImportLog GetImportLog(string path);
```

### Description

Retrieves logs generated during the import of the asset at `path`.

Additional resources: [ImportLog](AssetImporters.ImportLog.md), [AssetImportContext.LogImportError](AssetImporters.AssetImportContext.LogImportError.md), [AssetImportContext.LogImportWarning](AssetImporters.AssetImportContext.LogImportWarning.md).

```csharp
using UnityEngine;
using UnityEditor;

public class GetImportLogExample
{
    [MenuItem("Tools/GetImportLogExample")]
    static void Example()
    {
        var assetPath = "Path/To/Your/Asset";
        //Get import log for the specified asset
        var log = AssetImporter.GetImportLog(assetPath);
        
        //Log the import log entries
        if (log != null)
        {
            Debug.Log($"Import log for {assetPath}: {log.logEntries.Length} entries.");
            foreach (var entry in log.logEntries)
            {
                Debug.Log(entry.message);
            }
        }
        else
        {
            Debug.Log($"No import log found for {assetPath}");
        }
    }
}
```
