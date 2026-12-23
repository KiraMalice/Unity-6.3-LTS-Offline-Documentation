---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase-cacheServerConnectionChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase-cacheServerConnectionChanged.html"
source_sha256: dab0872f03c7966f3f5cad0e6051d7ccf7cb1cbd83fd130e05d23c6ba84ff8db
---

# [AssetDatabase](AssetDatabase.md).cacheServerConnectionChanged

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Use [CacheServerConnectionChangedParameters](CacheServerConnectionChangedParameters.md) for this event. |

### Description

Unity raises this event when Cache Server connection is changed.

```csharp
using UnityEngine;
using UnityEditor;

public class CacheServerConnectionChangedExample
{
    [MenuItem("AssetDatabase/Correct connection to the Cache Server")]
    static void CorrectChangeCacheServer()
    {
        var correctEndpoint = "192.168.1.210:8080";
        EditorSettings.cacheServerEndpoint = correctEndpoint;
        AssetDatabase.RefreshSettings();
    }

    [MenuItem("AssetDatabase/Wrong connection to the Cache Server")]
    static void WrongChangeCacheServer()
    {
        var invalidEndpoint = "Invalid IP Address";
        EditorSettings.cacheServerEndpoint = invalidEndpoint;
        AssetDatabase.RefreshSettings();
    }

    [InitializeOnLoadMethod]
    static void OncacheServerConnectionChanged()
    {
        AssetDatabase.cacheServerConnectionChanged += ConsoleLog;
    }

    static void ConsoleLog(CacheServerConnectionChangedParameters param)
    {
        Debug.Log("Connection Changed");
    }
}
```
