---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.RefreshSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.RefreshSettings.html"
source_sha256: f01bcef68a452f6bbfcc5034895490958cca13fd25c5ed8413a43ec734e26751
---

# [AssetDatabase](AssetDatabase.md).RefreshSettings

## Declaration

```csharp
public static void RefreshSettings();
```

### Description

Apply pending Editor Settings changes to the Asset pipeline.

Immediately applies any changes to the [EditorSettings](EditorSettings.md) properties for the cache server. If not called, then changes to these settings do not take effect until you restart the Editor.  
  
 List of the settings that require calling RefreshSettings to be applied:  
  
 • EditorSettings.cacheServerNamespacePrefix  
  
 • EditorSettings.cacheServerMode  
  
 • EditorSettings.cacheServerEndpoint  
  
 • EditorSettings.cacheServerEnableTls.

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
