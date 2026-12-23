---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-playModeStateChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-playModeStateChanged.html"
source_sha256: fbf67c9f0cd3d82465f358613205f5f37ccf9d9c4f5f195d1ed2aae3321e96f4
---

# [EditorApplication](EditorApplication.md).playModeStateChanged

## Declaration

```csharp

```

### Description

Event that is raised whenever the Editor's play mode state changes.

Add an event handler to this event to receive a notification that the play mode state has changed, as well as information about the state it has changed into.  
  
The following example script logs the Editor's play mode state to the console whenever if changes. Copy it into a file called PlayModeStateChangedExample.cs and put it in a folder called Editor.

```csharp
using UnityEngine;
using UnityEditor;

// ensure class initializer is called whenever scripts recompile
[InitializeOnLoadAttribute]
public static class PlayModeStateChangedExample
{
    // register an event handler when the class is initialized
    static PlayModeStateChangedExample()
    {
        EditorApplication.playModeStateChanged += LogPlayModeState;
    }

    private static void LogPlayModeState(PlayModeStateChange state)
    {
        Debug.Log(state);
    }
}
```

Additional resources: [PlayModeStateChange](PlayModeStateChange.md), [EditorApplication.isPlaying](EditorApplication-isPlaying.md), [EditorApplication.pauseStateChanged](EditorApplication-pauseStateChanged.md).
