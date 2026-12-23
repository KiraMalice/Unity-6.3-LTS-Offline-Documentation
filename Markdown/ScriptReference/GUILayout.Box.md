---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.Box.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.Box.html"
source_sha256: a982b870b2ce31bd1f590eb2ad79127e5ba7db1ea3bba2e17f6f7a0b525aa7db
---

# [GUILayout](GUILayout.md).Box

## Declaration

```csharp
public static void Box(Texture image,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void Box(string text,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void Box(GUIContent content,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void Box(Texture image,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void Box(string text,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void Box(GUIContent content,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | Text to display on the box. |
| image | [Texture](Texture.md) to display on the box. |
| content | Text, image and tooltip for this box. |
| style | The style to use. If left out, the `box` style from the current [GUISkin](GUISkin.md) is used. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Make an auto-layout box.

This will make a box that contains static text or images but not other GUI controls. If you want to make a rectangular container for a set of GUI controls, use one of the grouping functions ([BeginHorizontal](GUILayout.BeginHorizontal.md), [BeginVertical](GUILayout.BeginVertical.md), [BeginArea](GUILayout.BeginArea.md), etc...).  
  
![](../../StaticFiles/ScriptRefImages/GUILayoutBox.png)  
*Boxes in the Game View.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    Texture tex;

    void OnGUI()
    {
        if (!tex)
        {
            Debug.LogError("Missing texture, assign a texture in the inspector");
        }
        GUILayout.Box(tex);
        GUILayout.Box("This is a sized label");
    }
}
```
