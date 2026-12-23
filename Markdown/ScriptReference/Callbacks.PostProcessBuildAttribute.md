---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Callbacks.PostProcessBuildAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Callbacks.PostProcessBuildAttribute.html"
source_sha256: a4b05e8bfb9bfa0b24d08bd486630a77c56853cb0e43942a8002c7715151789d
---

# PostProcessBuildAttribute

class in
UnityEditor.Callbacks

/

Inherits from:[CallbackOrderAttribute](CallbackOrderAttribute.md)

## Declaration

```csharp

```

### Description

Add this attribute to a method to get a notification just after building the player.

```csharp
// C# example:
using UnityEngine;
using UnityEditor;
using UnityEditor.Callbacks;

public class MyBuildPostprocessor {
    [PostProcessBuildAttribute(1)]
    public static void OnPostprocessBuild(BuildTarget target, string pathToBuiltProject) {
        Debug.Log( pathToBuiltProject );
        }
}
```

PostProcessBuildAttribute has an option to provide an order index in the callback, starting at 0. This is useful if you have more than one PostProcessBuildAttribute callback, and you would like them to be called in a certain order. Callbacks are called in order, starting at zero.   
   
Additional resources: [IPostprocessBuildWithContext](Build.IPostprocessBuildWithContext.md)

### Inherited Members
