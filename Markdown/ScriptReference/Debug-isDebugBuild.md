---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Debug-isDebugBuild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Debug-isDebugBuild.html"
source_sha256: 340f9f51802a37bd88abc7e5674cdac1d4771fb7540e802ad45a1be0139102a3
---

# [Debug](Debug.md).isDebugBuild

[Switch to Manual](../Manual/class-Debug.md "Go to Debug Component in the Manual")

## Declaration

```csharp
public static bool isDebugBuild;
```

### Description

In the Build Settings dialog there is a check box called "Development Build".

If it is checked isDebugBuild will be true.
In the editor `isDebugBuild` always returns true.
It is recommended to remove all calls to [Debug.Log](Debug.Log.md) when deploying a game, this way you can
easily deploy beta builds with debug prints and final builds without.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Log some debug information only if this is a debug build
        if (Debug.isDebugBuild)
        {
            Debug.Log("This is a debug build!");
        }
    }
}
```
