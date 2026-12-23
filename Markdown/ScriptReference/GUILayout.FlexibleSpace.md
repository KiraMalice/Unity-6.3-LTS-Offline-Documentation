---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.FlexibleSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.FlexibleSpace.html"
source_sha256: d1cf59084e2d0879f5e822dc1a150179dcbc84722e66e4e5706b775138112111
---

# [GUILayout](GUILayout.md).FlexibleSpace

## Declaration

```csharp
public static void FlexibleSpace();
```

### Description

Insert a flexible space element.

Flexible spaces use up any leftover space in a layout.  
  
**Note:** This will override the [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md) and [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md)  
  
![](../../StaticFiles/ScriptRefImages/GUILayoutFlexibleSpace.png)  
*Flexible Space in a GUILayout Area.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    float sliderValue = 1.0f;

    void OnGUI()
    {
        // Wrap everything in the designated GUI Area
        GUILayout.BeginArea(new Rect(0, 0, 200, 60));
        // Begin the singular Horizontal Group
        GUILayout.BeginHorizontal();
        // Place a Button normally
        GUILayout.RepeatButton("A button with\ntwo lines");
        // Place a space between the button and the vertical area
        // so it fits the whole area
        GUILayout.FlexibleSpace();
        // Arrange two more Controls vertically beside the Button
        GUILayout.BeginVertical();
        GUILayout.Box("Value:" + Mathf.Round(sliderValue));
        sliderValue = GUILayout.HorizontalSlider(sliderValue, 0.0f, 10f);

        // End the Groups and Area
        GUILayout.EndVertical();
        GUILayout.EndHorizontal();
        GUILayout.EndArea();
    }
}
```
