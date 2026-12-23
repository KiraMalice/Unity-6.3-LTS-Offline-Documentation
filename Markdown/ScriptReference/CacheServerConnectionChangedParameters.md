---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CacheServerConnectionChangedParameters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CacheServerConnectionChangedParameters.html"
source_sha256: d036ae2b1946af275ddc8841654c3560e228d860dec35bb4326d991010ed759f
---

# CacheServerConnectionChangedParameters

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Struct used for [AssetDatabase.cacheServerConnectionChanged](AssetDatabase-cacheServerConnectionChanged.md).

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
