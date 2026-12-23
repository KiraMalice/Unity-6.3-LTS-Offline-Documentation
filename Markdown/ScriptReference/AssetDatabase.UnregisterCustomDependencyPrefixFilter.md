---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.UnregisterCustomDependencyPrefixFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.UnregisterCustomDependencyPrefixFilter.html"
source_sha256: 1dd20bfb147edfe0a338902b90cbba5dd59a0d4aa124ae8cbc9b5ef6c2430896
---

# [AssetDatabase](AssetDatabase.md).UnregisterCustomDependencyPrefixFilter

## Declaration

```csharp
public static uint UnregisterCustomDependencyPrefixFilter(string prefixFilter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| prefixFilter | Prefix filter for the custom dependencies to unregister. |

### Returns

**uint**
Number of custom dependencies removed.

### Description

Removes custom dependencies that match the prefixFilter.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEngine.Assertions;
public class CustomDependenciesExample
{
    public static void AddAndRemoveCustomDependencies()
    {
        // Example to to illustrate how UnregisterCustomDependencyPrefixFilter works. Not a useful scenario.
        AssetDatabase.RegisterCustomDependency("MyDependencySystem/DepA", Hash128.Compute("Hello"));
        AssetDatabase.RegisterCustomDependency("MyDependencySystem/DepB", Hash128.Compute("World"));

        var unregistered = AssetDatabase.UnregisterCustomDependencyPrefixFilter("MyDependencySystem/");
        Assert.AreEqual(2, unregistered);
    }
}
```
