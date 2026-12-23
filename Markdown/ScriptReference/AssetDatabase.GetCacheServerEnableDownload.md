---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetCacheServerEnableDownload.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetCacheServerEnableDownload.html"
source_sha256: 6a332c84c3cd4dce1f5b74d2eac1c32c798ba54a5d2e8545892972dd131140b0
---

# [AssetDatabase](AssetDatabase.md).GetCacheServerEnableDownload

## Declaration

```csharp
public static bool GetCacheServerEnableDownload();
```

### Returns

**bool**
Returns true when Download from the Cache Server is enabled. Returns false otherwise.

### Description

Gets the Cache Server Download option from Editor Settings.

```csharp
using UnityEngine;
using UnityEditor;

public class AssetDatabaseExamples : MonoBehaviour

{
    [MenuItem("AssetDatabase/Set Cache Server Project Settings")]
    static void SetCacheServerProjectSettings()
    {
        EditorSettings.cacheServerMode = CacheServerMode.Enabled;
        Debug.Log("Is Cache Server enabled? - " + AssetDatabase.IsCacheServerEnabled());

        EditorSettings.cacheServerEndpoint = "192.168.31.210:10443";
        Debug.Log("Cache Server IP and Port number: " + AssetDatabase.GetCacheServerAddress() + ":" + AssetDatabase.GetCacheServerPort());

        EditorSettings.cacheServerEnableAuth = false;
        EditorSettings.cacheServerEnableTls = false;

        EditorSettings.cacheServerEnableDownload = true;
        Debug.Log("Is Cache Server download enabled? - " + AssetDatabase.GetCacheServerEnableDownload());

        EditorSettings.cacheServerEnableUpload = true;
        Debug.Log("Is Cache Server upload enabled? - " + AssetDatabase.GetCacheServerEnableUpload());

        EditorSettings.cacheServerNamespacePrefix = "default";
        Debug.Log("Cache Server Namespace prefix: " + AssetDatabase.GetCacheServerNamespacePrefix());

        //This command is required to apply changes to some of the EditorSettings properties above
        AssetDatabase.RefreshSettings();
    }
}
```
