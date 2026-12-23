---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/InitializeOnLoadAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/InitializeOnLoadAttribute.html"
source_sha256: ccd61c2d148bed1732f4f133aa7a5d8ef44000a6cb74cf004c6b1d78e691a0df
---

# InitializeOnLoadAttribute

class in
UnityEditor

## Declaration

```csharp

```

### Description

Allows you to initialize an Editor class when Unity loads, and when your scripts are recompiled.

Static constructors with this attribute are called when scripts in the project are recompiled, also known as a [Domain Reload](../Manual/domain-reloading.md)). This happens when:

- Unity first loads your project.
- Unity detects modifications to scripts, if **Auto Refresh** is enabled in the Asset Pipeline section of the [Preferences window](../Manual/preferences-asset-pipeline.md)).
- Entering Play mode, if domain reload is enabled in your [Play Mode configuration](../Manual/configurable-enter-play-mode.md)).

Avoid asset operations such as asset loading in `InitializeOnLoad` methods. `InitializeOnLoad` methods are called before asset import completes, which means asset loading from this context can fail, resulting in a null object. To do initialization after a domain reload that requires asset operations, use the [AssetPostprocessor.OnPostprocessAllAssets](AssetPostprocessor.OnPostprocessAllAssets.md) callback. This callback supports all asset operations and has a parameter that signals if there was a domain reload.  
  
Additional resources: [InitializeOnLoadMethodAttribute](InitializeOnLoadMethodAttribute.md).

```csharp
// The following code example defines a small custom class decorated with `[InitializeOnLoad]`
// and assigns a member method to the `EditorApplication.update` delegate so that it runs and begins
// printing to the console on Editor launch.


using UnityEditor;
using UnityEngine;

// InitializeOnLoad ensures this code runs on Editor launch
[InitializeOnLoad]
class MyClass
{
    // Define a static constructor in which we assign the custom Update method to the delegate
    static MyClass ()
    {
        EditorApplication.update += Update;
    }

    // Define a method with the required signature that performs work we want to do on launch
    static void Update ()
    {
        Debug.Log("Updating");
    }
}
```
