---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.DisplayProgressBar.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.DisplayProgressBar.html"
source_sha256: 1fdd2a4c54792545a3a8bec8639e9d83c3f99c1f5c457f41ac21a6c6d3653346
---

# [EditorUtility](EditorUtility.md).DisplayProgressBar

## Declaration

```csharp
public static void DisplayProgressBar(string title,
string info,
float progress);
```

### Description

Displays or updates a progress bar.

The window title will be set to `title` and the info will be set to `info`.
Progress should be set to a value between 0.0 and 1.0, where 0 means nothing done and 1.0 means 100% completed.  
  
This is useful when you perform a long blocking operation in an Editor script, and want to notify the user about the progress.
Use this method for long operations that make the editor non-responsive. For long operations that happen in the background, use the [Progress](Progress.md) class instead.  
  
After you display the progress bar, clear it using [ClearProgressBar](EditorUtility.ClearProgressBar.md).  
  
Additional resources: [DisplayCancelableProgressBar](EditorUtility.DisplayCancelableProgressBar.md), [ClearProgressBar](EditorUtility.ClearProgressBar.md) methods, [Progress](Progress.md) class.  
  
![](../../StaticFiles/ScriptRefImages/EditorUtilityDisplayProgressBar.png)  
*Progress bar in the Editor.*

```csharp
using System.Threading;
using UnityEditor;
using UnityEngine;

// Shows a progress bar for the specified number of seconds.
public class EditorUtilityDisplayProgressBar : EditorWindow
{
    public float secs = 5f;
    [MenuItem("Examples/Progress Bar Usage")]
    static void Init()
    {
        var window = GetWindow(typeof(EditorUtilityDisplayProgressBar));
        window.Show();
    }

    void OnGUI()
    {
        secs = EditorGUILayout.Slider("Time to wait:", secs, 1.0f, 20.0f);
        if (GUILayout.Button("Display bar"))
        {
            var step = 0.1f;
            for (float t = 0; t < secs; t += step)
            {
                EditorUtility.DisplayProgressBar("Simple Progress Bar", "Doing some work...", t / secs);
                // Normally, some computation happens here.
                // This example uses Sleep.
                Thread.Sleep((int)(step * 1000.0f));
            }
            EditorUtility.ClearProgressBar();
        }
    }
}
```
