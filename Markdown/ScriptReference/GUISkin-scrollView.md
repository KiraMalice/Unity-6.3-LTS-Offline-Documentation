---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-scrollView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-scrollView.html"
source_sha256: e417008c06888db375765644aedbc842e7b6c3de62cf3b76aa2d6da487a1034a
---

# [GUISkin](GUISkin.md).scrollView

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle scrollView;
```

### Description

Style used by default for the background of ScrollView controls (see [GUI.BeginScrollView](GUI.BeginScrollView.md)).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the background of the ScrollView controls
    // of the current GUISkin.

    Vector2 scrollPosition = Vector2.zero;
    public GUIStyle style;

    void OnGUI()
    {
        GUI.skin.scrollView = style;
        // rect and put it in a small rect on the screen.
        scrollPosition = GUI.BeginScrollView(new Rect(10, 300, 100, 100),
            scrollPosition, new Rect(0, 0, 220, 200));

        // Make four buttons - one in each corner. The coordinate system is defined
        // by the last parameter to BeginScrollView.
        GUI.Button(new Rect(0, 0, 100, 20), "Top-left");
        GUI.Button(new Rect(120, 0, 100, 20), "Top-right");
        GUI.Button(new Rect(0, 180, 100, 20), "Bottom-left");
        GUI.Button(new Rect(120, 180, 100, 20), "Bottom-right");

        // End the scroll view that we began above.
        GUI.EndScrollView();
    }
}
```
