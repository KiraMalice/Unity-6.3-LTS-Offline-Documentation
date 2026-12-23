---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-isPlaying.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-isPlaying.html"
source_sha256: e1a3814347f686b2dbd5d3007a6c1138dcd37bc6768419a52f27b7290be850d7
---

# [EditorApplication](EditorApplication.md).isPlaying

## Declaration

```csharp
public static bool isPlaying;
```

### Description

Whether the Editor is in Play mode.

Returns true if the Editor is in Play mode. Setting [isPlaying](EditorApplication-isPlaying.md) delays the result until after all script code has completed for this frame.
This also returns true if the Editor is paused.  
  
Additional resources: [isPaused](EditorApplication-isPaused.md), [isPlayingOrWillChangePlaymode](EditorApplication-isPlayingOrWillChangePlaymode.md).

```csharp
using UnityEngine;
using UnityEditor;

// The following is a simple example where EditorApplication.isPlaying is watched to
// report whether the Editor is in Play mode.

public class EditorPlaying : EditorWindow
{
    [MenuItem("Examples/EditorApplication.isPlaying demo")]
    static void Init()
    {
        EditorWindow window = GetWindow(typeof(EditorPlaying));
        window.position = new Rect(100, 100, 150, 50);
        window.Show();
    }

    void OnGUI()
    {
        if (EditorApplication.isPlaying)
        {
            EditorGUILayout.LabelField("Playing");
        }
        else
        {
            EditorGUILayout.LabelField("Not playing");
        }
    }
}
```
