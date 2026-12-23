---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.Label.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.Label.html"
source_sha256: 212a45ebc85729a61e7d216b03f0408b7cc532ea71d7847df3c76859f73fe234
---

# [GUILayout](GUILayout.md).Label

## Declaration

```csharp
public static void Label(Texture image,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void Label(string text,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void Label(GUIContent content,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void Label(Texture image,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void Label(string text,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void Label(GUIContent content,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | Text to display on the label. |
| image | [Texture](Texture.md) to display on the label. |
| content | Text, image and tooltip for this label. |
| style | The style to use. If left out, the `label` style from the current [GUISkin](GUISkin.md) is used. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Make an auto-layout label.

Labels have no user interaction, do not catch mouse clicks and are always rendered in normal style. If you want to make a control that responds visually to user input, use a [Box](GUILayout.Box.md) control  
  
![](../../StaticFiles/ScriptRefImages/GUILayoutLabel.png)  
*Label in the Game View.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    // Draws a texture and a label after the Texture
    // using GUILayout.
    Texture tex;

    void OnGUI()
    {
        if (!tex)
        {
            Debug.LogError("Missing texture, assign a texture in the inspector");
        }
        GUILayout.Label(tex);
        GUILayout.Label("This is an sized label");
    }
}
```
