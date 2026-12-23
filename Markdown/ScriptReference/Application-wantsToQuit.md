---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-wantsToQuit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-wantsToQuit.html"
source_sha256: 8c9ba5626f7579f046b4b564cbf3534096b1b47b33ceaabbc397bf26656f2a6d
---

# [Application](Application.md).wantsToQuit

## Declaration

```csharp

```

### Description

Unity raises this event when the Player application wants to quit.

Add an event handler to this event to receive a notification that application is attempting to quit.  
  
When this event is raised the quit process has started but can be cancelled. This means the player is not guaranteed to quit. For a guaranteed quit event take a look at [Application.quitting](Application-quitting.md).  
  
Returns true and the quit process continues.
Returns false and the quit process cancels.  
  
**Note**: The return value of this event is ignored when exiting Play mode in the Editor.  
  
**Important**: The return value has no effect on iOS or iPadOS. The `Application.wantsToQuit` can't prevent termination in iOS or iPadOS.

```csharp
using UnityEngine;

public class PlayerWantsToQuitExample
{
    static bool WantsToQuit()
    {
        Debug.Log("Player prevented from quitting.");
        return false;
    }

    [RuntimeInitializeOnLoadMethod]
    static void RunOnStart()
    {
        Application.wantsToQuit += WantsToQuit;
    }
}
```

Additional resources: [Application.quitting](Application-quitting.md).
