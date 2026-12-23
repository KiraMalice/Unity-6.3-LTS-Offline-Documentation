---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-isPaused.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-isPaused.html"
source_sha256: a87219ed84fc81e0af253e0dd1eef08fa81c938f6a5aa0137eef2779c472ba83
---

# [EditorApplication](EditorApplication.md).isPaused

## Declaration

```csharp
public static bool isPaused;
```

### Description

Whether the Editor is paused.

This returns true if the Editor is paused. Use this to change the pause state programmatically, like pressing the Pause button in the main toolbar.  
  
This also returns true when you press the Step button in the main toolbar or when you call [Step](EditorApplication.Step.md).  
  
Additional resources: [isPlaying](EditorApplication-isPlaying.md).

```csharp
// Simple Editor script that confirms that the game
// is paused.

using UnityEditor;
using UnityEngine;

public class isPausedExample
{
    [MenuItem("Examples/Scene paused in Play mode")]
    static void EditorPlaying()
    {
        if (EditorApplication.isPaused)
        {
            Debug.Log("Paused");
        }
    }
}
```
