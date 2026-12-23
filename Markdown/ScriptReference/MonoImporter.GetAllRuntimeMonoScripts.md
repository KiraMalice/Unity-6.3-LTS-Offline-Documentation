---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoImporter.GetAllRuntimeMonoScripts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoImporter.GetAllRuntimeMonoScripts.html"
source_sha256: b05bf5960ed70908f50da20861d6764cc9c55766d50abbcc1de7385e1e86f540
---

# [MonoImporter](MonoImporter.md).GetAllRuntimeMonoScripts

## Declaration

```csharp
public static MonoScript[] GetAllRuntimeMonoScripts();
```

### Returns

**MonoScript[]**
Returns an array of scripts.

### Description

Gets an array of scripts that will be available at runtime.

Additional resources: [AssetDatabase.FindAssets](AssetDatabase.FindAssets.md).

```csharp
using UnityEngine;
using UnityEditor;

class Example
{
    [MenuItem("Examples/Get Scripts Available at Runtime")]
    public static void GetScriptsAvailableAtRuntime()
    {
        foreach (var monoScript in MonoImporter.GetAllRuntimeMonoScripts())
        {
            Debug.Log($"Class: {monoScript.GetClass()}, Name: {monoScript.name}");
        }
    }
}
```
