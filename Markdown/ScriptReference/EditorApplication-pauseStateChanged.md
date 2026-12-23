---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-pauseStateChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-pauseStateChanged.html"
source_sha256: e95749d683fd20b0d3db825dd88e559aacc452a326121a691e98ac9761053b42
---

# [EditorApplication](EditorApplication.md).pauseStateChanged

## Declaration

```csharp

```

### Description

Event that is raised whenever the Editor's pause state changes.

Add an event handler to this event to receive a notification that the pause state has changed, as well as information about the state it has changed into.  
  
Note that the Editor may be paused or unpaused in both edit mode and play mode, so you should test [isPlaying](EditorApplication-isPlaying.md) inside your event handler if you need to discriminate between these two conditions.  
  
The following example script logs the Editor's pause state to the console whenever if changes. Copy it into a file called PauseStateChangedExample.cs and put it in a folder called Editor.

```csharp
using UnityEngine;
using UnityEditor;

// ensure class initializer is called whenever scripts recompile
[InitializeOnLoadAttribute]
public static class PauseStateChangedExample
{
    // register an event handler when the class is initialized
    static PauseStateChangedExample()
    {
        EditorApplication.pauseStateChanged += LogPauseState;
    }

    private static void LogPauseState(PauseState state)
    {
        Debug.Log(state);
    }
}
```

Additional resources: [PauseState](PauseState.md), [EditorApplication.isPaused](EditorApplication-isPaused.md), [EditorApplication.playModeStateChanged](EditorApplication-playModeStateChanged.md).
