---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.ColorField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.ColorField.html"
source_sha256: 562e685f4600cb38cac83b01fed4395b11394de5c1f87f8cee03e80f8bc38e9c
---

# [EditorGUILayout](EditorGUILayout.md).ColorField

## Declaration

```csharp
public static Color ColorField(Color value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Color ColorField(string label,
Color value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Color ColorField(GUIContent label,
Color value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Color ColorField(GUIContent label,
Color value,
bool showEyedropper,
bool showAlpha,
bool hdr,
params GUILayoutOption[] options);
```

## Declaration

```csharp
Obsolete 


public static Color ColorField(GUIContent label,
Color value,
bool showEyedropper,
bool showAlpha,
bool hdr,
ColorPickerHDRConfig hdrConfig,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label to display in front of the field. |
| value | The color to edit. |
| showEyedropper | If true, the color picker should show the eyedropper control. If false, don't show it. |
| showAlpha | If true, allow the user to set an alpha value for the color. If false, hide the alpha component. |
| hdr | If true, treat the color as an HDR value. If false, treat it as a standard LDR value. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**Color**
The color selected by the user.

### Description

Make a field for selecting a [Color](Color.md).

![](../../StaticFiles/ScriptRefImages/MassiveColorChange.png)
  
*Change the color of the selected GameObjects.*

```csharp
using UnityEngine;
using UnityEditor;

// Change the color of the selected GameObjects.

public class ExampleClass : EditorWindow
{
    Color matColor = Color.white;

    [MenuItem("Examples/Mass Color Change")]
    static void Init()
    {
        EditorWindow window = GetWindow(typeof(ExampleClass));
        window.Show();
    }

    void OnGUI()
    {
        matColor = EditorGUILayout.ColorField("New Color", matColor);

        if (GUILayout.Button("Change!"))
            ChangeColors();
    }

    private void ChangeColors()
    {
        if (Selection.activeGameObject)
            foreach (GameObject t in Selection.gameObjects)
            {
                Renderer rend = t.GetComponent<Renderer>();

                if (rend != null)
                    rend.sharedMaterial.color = matColor;
            }
    }
}
```
