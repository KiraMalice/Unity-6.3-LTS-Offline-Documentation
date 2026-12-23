---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.ScrollTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.ScrollTo.html"
source_sha256: 27577660a4c124fbb5121f767695f7064206ca291ddb805c57e4f692d06816d1
---

# [GUI](GUI.md).ScrollTo

## Declaration

```csharp
public static void ScrollTo(Rect position);
```

### Description

Scrolls all enclosing scrollviews so they try to make `position` visible.

```csharp
// Draws a Scroll view with 2 buttons inside.
// When clicked each button it moves the scroll
// where the other button is located

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Vector2 scrollPos = Vector2.zero;
    void OnGUI()
    {
        scrollPos = GUI.BeginScrollView(new Rect(10, 10, 100, 50), scrollPos, new Rect(0, 0, 220, 10));

        if (GUI.Button(new Rect(0, 0, 100, 20), "Go Right"))
            GUI.ScrollTo(new Rect(120, 0, 100, 20));

        if (GUI.Button(new Rect(120, 0, 100, 20), "Go Left"))
            GUI.ScrollTo(new Rect(0, 0, 100, 20));

        GUI.EndScrollView();
    }
}
```
