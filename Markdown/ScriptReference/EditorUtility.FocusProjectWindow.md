---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.FocusProjectWindow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.FocusProjectWindow.html"
source_sha256: fbacd1b7165e4b2134aff967c4fcf867303bc0917fe6ab9d80d0442259307d9e
---

# [EditorUtility](EditorUtility.md).FocusProjectWindow

## Declaration

```csharp
public static void FocusProjectWindow();
```

### Description

Brings the project window to the front and focuses it.

This is commonly called after a menu item that creates and selects an asset is invoked.  
  
![](../../StaticFiles/ScriptRefImages/EditorUtilityFocusProjectWindow.png)  
*Changes the color of the selected GameObjects.*

```csharp
using UnityEngine;
using UnityEditor;

public class FocusProjectWindowExample : EditorWindow
{
    static Color    matColor = Color.white;


    [MenuItem("Example/Color Change")]
    static void Init()
    {
        // Get existing open window or if none, make a new one:
        FocusProjectWindowExample window = (FocusProjectWindowExample)EditorWindow.GetWindow(typeof(FocusProjectWindowExample));
        window.Show();
    }

    void OnGUI()
    {
        matColor = EditorGUI.ColorField(new Rect(3, 3, position.width - 6, 15), "New Color:", matColor);
        if (GUI.Button(new Rect(3, 25, position.width - 6, 30), "Change"))
            ChangeColors();
    }

    void ChangeColors()
    {
        if (Selection.activeGameObject)
        {
            foreach (GameObject t in Selection.gameObjects)
            {
                Renderer rend = t.GetComponent<Renderer>();

                if (rend)
                    rend.sharedMaterial.color = matColor;
            }
        }

        EditorUtility.FocusProjectWindow();
    }

    void OnInspectorUpdate()
    {
        Repaint();
    }
}
```
