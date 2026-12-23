---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.ColorField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.ColorField.html"
source_sha256: a4594e4e5cc24bbcc2854542d378a5b40b96b43b7e5e6345678cb1b898180f31
---

# [EditorGUI](EditorGUI.md).ColorField

## Declaration

```csharp
public static Color ColorField(Rect position,
Color value);
```

## Declaration

```csharp
public static Color ColorField(Rect position,
string label,
Color value);
```

## Declaration

```csharp
public static Color ColorField(Rect position,
GUIContent label,
Color value);
```

## Declaration

```csharp
public static Color ColorField(Rect position,
GUIContent label,
Color value,
bool showEyedropper,
bool showAlpha,
bool hdr);
```

## Declaration

```csharp
Obsolete 


public static Color ColorField(Rect position,
GUIContent label,
Color value,
bool showEyedropper,
bool showAlpha,
bool hdr,
ColorPickerHDRConfig hdrConfig);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the field. |
| label | Optional label to display in front of the field. |
| value | The color to edit. |
| showEyedropper | If true, the color picker should show the eyedropper control. If false, don't show it. |
| showAlpha | If true, allow the user to set an alpha value for the color. If false, hide the alpha component. |
| hdr | If true, treat the color as an HDR value. If false, treat it as a standard LDR value. |

### Returns

**Color**
The color selected by the user.

### Description

Makes a field for selecting a [Color](Color.md).

![](../../StaticFiles/ScriptRefImages/EditorGUIColorField.png)
  
*Color field in an Editor Window.*

```csharp
using UnityEngine;
using UnityEditor;

// Change The color of the selected Game Objects
class EditorGUIColorField : EditorWindow
{
    Color matColor  = Color.white;

    [MenuItem("Examples/Mass Color Change")]

    static void Init()
    {
        var window = GetWindow<EditorGUIColorField>();
        window.position = new Rect(0, 0, 170, 60);
        window.Show();
    }

    void OnGUI()
    {
        matColor = EditorGUI.ColorField(new Rect(3, 3, position.width - 6, 15),
            "New Color:",
            matColor);
        if (GUI.Button(new Rect(3, 25, position.width - 6, 30), "Change!"))
        {
            ChangeColors();
        }
    }

    void ChangeColors()
    {
        if (Selection.activeGameObject)
        {
            foreach (GameObject obj in Selection.gameObjects)
            {
                Renderer rend = obj.GetComponent<Renderer>();

                if (rend != null)
                {
                    rend.sharedMaterial.color = matColor;
                }
            }
        }
    }
}
```
