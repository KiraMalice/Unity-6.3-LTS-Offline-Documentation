---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.CanConnectToCacheServer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.CanConnectToCacheServer.html"
source_sha256: f6fe020511e642ff830a2de29d009bcaac13ffc4a7c9ed6236c073f13c84e7c5
---

# [AssetDatabase](AssetDatabase.md).CanConnectToCacheServer

## Declaration

```csharp
public static bool CanConnectToCacheServer(string ip,
ushort port);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ip | The IP address of the Cache Server. |
| port | The Port number of the Cache Server. |

### Returns

**bool**
Returns true when Editor can connect to the Cache Server. Returns false otherwise.

### Description

Checks the availability of the Cache Server.

```csharp
using UnityEngine;
using UnityEditor;

public class AssetDatabaseExamples : MonoBehaviour

{
    [MenuItem("AssetDatabase/Debugging Connection to the Cache Server")]
    static void DebuggingConnectionToTheCacheServer()
    {
        //This will Enable Cache Server in Project Settings
        EditorSettings.cacheServerMode = CacheServerMode.Enabled;
        Debug.Log("Is Cache Server Enabled? - " + AssetDatabase.IsCacheServerEnabled());

        var cacheServerIP = "10.37.44.195";
        ushort cacheServerPort = 10443;

        if (AssetDatabase.IsConnectedToCacheServer() == false)
        {
            if (AssetDatabase.CanConnectToCacheServer(cacheServerIP, cacheServerPort) == false)
            {
                Debug.Log("Cache server is not available, check IP address and Port Number");
            }

            else
            {
                Debug.Log("Cache server is available, but not connected now. Set correct IP and Port Number in Project Settings");
            }
        }

        else
        {
            Debug.Log("Cache Server is connected");
            Debug.Log("Cache Server IP: " + AssetDatabase.GetCacheServerAddress());
            Debug.Log("Cache Server Port Number: " + AssetDatabase.GetCacheServerPort());
        }
    }
}
```
