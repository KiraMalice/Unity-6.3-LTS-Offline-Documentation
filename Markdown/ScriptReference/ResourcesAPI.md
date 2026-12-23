---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ResourcesAPI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ResourcesAPI.html"
source_sha256: 96056b5eba79d149b821d74cbb9ce55b299259844c7f35f198c3933b4d1edd00
---

# ResourcesAPI

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Derive from this base class to provide alternative implementations to the C# behavior of specific [Resources](Resources.md) methods.

The example provided logs the time taken to handle slower Resources APIs to the player or editor log.

```csharp
using System;
using System.Diagnostics;
using UnityEngine;
using Object = UnityEngine.Object;
using Debug = UnityEngine.Debug;

public class ResourcesPerformanceLogger : ResourcesAPI
{
    [RuntimeInitializeOnLoadMethod]
    static void OnRuntimeMethodLoad()
    {
        ResourcesAPI.overrideAPI = new ResourcesPerformanceLogger();
    }

    protected override Object[] FindObjectsOfTypeAll(Type systemTypeInstance)
    {
        Stopwatch timer = new Stopwatch();
        timer.Start();
        Object[] results = base.FindObjectsOfTypeAll(systemTypeInstance);
        timer.Stop();
        Debug.Log($"FindObjectsOfTypeAll({systemTypeInstance}) Time: {timer.Elapsed}");
        return results;
    }

    protected override Shader FindShaderByName(string name)
    {
        Stopwatch timer = new Stopwatch();
        timer.Start();
        Shader result = base.FindShaderByName(name);
        timer.Stop();
        Debug.Log($"FindShaderByName({name}) Time: {timer.Elapsed}");
        return result;
    }

    protected override Object[] LoadAll(string path, Type systemTypeInstance)
    {
        Stopwatch timer = new Stopwatch();
        timer.Start();
        Object[] results = base.LoadAll(path, systemTypeInstance);
        timer.Stop();
        Debug.Log($"LoadAll({path}, {systemTypeInstance}) Time: {timer.Elapsed}");
        return results;
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [overrideAPI](ResourcesAPI-overrideAPI.md) | The specific ResourcesAPI instance to use to handle overridden Resources methods. |

### Protected Methods

| Method | Description |
| --- | --- |
| [FindObjectsOfTypeAll](ResourcesAPI.FindObjectsOfTypeAll.md) | Override for customizing the behavior of the Resources.FindObjectsOfTypeAll function. |
| [FindShaderByName](ResourcesAPI.FindShaderByName.md) | Override for customizing the behavior of the Shader.Find function. |
| [Load](ResourcesAPI.Load.md) | Override for customizing the behavior of the Resources.Load function. |
| [LoadAll](ResourcesAPI.LoadAll.md) | Override for customizing the behavior of the Resources.LoadAll function. |
| [LoadAsync](ResourcesAPI.LoadAsync.md) | Override for customizing the behavior of the Resources.LoadAsync function. |
| [UnloadAsset](ResourcesAPI.UnloadAsset.md) | Override for customizing the behavior of the Resources.Unload function. |
