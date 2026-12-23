---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetCurrentCacheServerIp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetCurrentCacheServerIp.html"
source_sha256: b0990ccb2eddeebd832066a8f61ab4a8fab74940579059ec77c91b9c980b181b
---

# [AssetDatabase](AssetDatabase.md).GetCurrentCacheServerIp

## Declaration

```csharp
public static string GetCurrentCacheServerIp();
```

### Returns

**string**
Returns a string representation of the current Cache Server IP address.

### Description

Gets the IP address of the Cache Server currently in use by the Editor.

```csharp
using UnityEditor;
using UnityEngine;

public class AssetDatabaseExamples : AssetPostprocessor
{
    static void OnPostprocessAllAssets(string[] importedAssets, string[] deletedAssets, string[] movedAssets, string[] movedFromAssetPaths)
    {
        //Throw a warning in the console if Cache Server IP is not set or could not be connected to
        if(AssetDatabase.GetCurrentCacheServerIp() == "")
            Debug.LogWarning("Cache Server IP is not set!");
    }
}
```
