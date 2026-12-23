---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.DropShadowLabel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.DropShadowLabel.html"
source_sha256: e9016e325ff952eeda8cb27ce1e72cc9fa853e9d923062c616d3d79651b3cfdd
---

# [EditorGUI](EditorGUI.md).DropShadowLabel

## Declaration

```csharp
public static void DropShadowLabel(Rect position,
string text);
```

## Declaration

```csharp
public static void DropShadowLabel(Rect position,
GUIContent content);
```

## Declaration

```csharp
public static void DropShadowLabel(Rect position,
string text,
GUIStyle style);
```

## Declaration

```csharp
public static void DropShadowLabel(Rect position,
GUIContent content,
GUIStyle style);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Where to show the label. |
| content | Text to show @style style to use. |

### Description

Draws a label with a drop shadow.

Not superfast, so use with caution.  
  
![](../../StaticFiles/ScriptRefImages/EditorGUIDropShadowLabel.png)  
*Shadow Label in and editor window.*

```csharp
using UnityEngine;
using UnityEditor;

public class EditorGUIDropShadowLabel : EditorWindow
{
    // Write some text using a Shadow Label.
    string text = "This is some text with a Shadow Label";

    [MenuItem("Examples/Shadow Label")]
    static void Init()
    {
        var window = GetWindow<EditorGUIDropShadowLabel>();
        window.position = new Rect(0, 0, 250, 60);
        window.Show();
    }

    void OnGUI()
    {
        EditorGUI.DropShadowLabel(new Rect(0, 5, 245, 20), text);

        if (GUI.Button(new Rect(0, 30, 250, 20), "Close"))
            this.Close();
    }

    void OnInspectorUpdate()
    {
        Repaint();
    }
}
```
