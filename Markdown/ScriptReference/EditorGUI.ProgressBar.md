---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.ProgressBar.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.ProgressBar.html"
source_sha256: ccf42c6edaff349633603c94e36b701a31036621611fe90c154683bd3a11f90e
---

# [EditorGUI](EditorGUI.md).ProgressBar

## Declaration

```csharp
public static void ProgressBar(Rect position,
float value,
string text);
```

### Parameters

| Parameter | Description |
| --- | --- |
| totalPosition | Rectangle on the screen to use in total for both the control. |
| value | Value that is shown. |

### Description

Makes a progress bar.

Value goes from 0 to 1, where 0 means 0% of the bar filled and 1
means the bar is at 100% fully filled  
  
![](../../StaticFiles/ScriptRefImages/EditorGUIProgressBar.png)  
*Progress bar in an Editor Window.*

```csharp
using UnityEngine;
using System.Collections;
using UnityEditor;

// Draw the armor and damage with bars in an Editor Window

public class EditorGUIProgressBar : EditorWindow
{
    float armor = 20;
    float damage  = 80;

    [MenuItem("Examples/Display Info")]

    static void Init()
    {
        EditorWindow window = GetWindow(typeof(EditorGUIProgressBar), false, "DisplayInfo");
        window.Show();
    }

    void OnGUI()
    {
        armor = EditorGUI.IntSlider(new Rect(3, 3, position.width - 6, 15), "Armor", Mathf.RoundToInt(armor), 0, 100);
        damage = EditorGUI.IntSlider(new Rect(3, 25, position.width - 6, 15), "Damage", Mathf.RoundToInt(damage), 0, 100);

        EditorGUI.ProgressBar(new Rect(3, 45, position.width - 6, 20), armor / 100, "Armor");
        EditorGUI.ProgressBar(new Rect(3, 70, position.width - 6, 20), damage / 100, "Damage");
    }
}
```
