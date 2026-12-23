---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetCacheServerNamespacePrefix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetCacheServerNamespacePrefix.html"
source_sha256: 07dc0b310de9919cd8e455248ee5de72494143a137448d2bbc1caf6861dc6ca7
---

# [AssetDatabase](AssetDatabase.md).GetCacheServerNamespacePrefix

## Declaration

```csharp
public static string GetCacheServerNamespacePrefix();
```

### Returns

**string**
Returns the Namespace prefix for the Cache Server.

### Description

Gets the Cache Server Namespace prefix set in Editor Settings.

Note: If you set a new value for the Namespace prefix your new settings are not applied until you call AssetDatabase.RefreshSettings(). However, this method will return the value you have set regardless of whether you have applied the setting or no.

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
