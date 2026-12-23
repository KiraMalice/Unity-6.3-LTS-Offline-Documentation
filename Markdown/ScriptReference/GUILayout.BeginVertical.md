---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.BeginVertical.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.BeginVertical.html"
source_sha256: d903144dadb7dabe3d66e3fee2ded67f6e4d25e605de9f1c9d8fae5f97b0ae59
---

# [GUILayout](GUILayout.md).BeginVertical

## Declaration

```csharp
public static void BeginVertical(params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void BeginVertical(GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void BeginVertical(string text,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void BeginVertical(Texture image,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void BeginVertical(GUIContent content,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | Text to display on group. |
| image | [Texture](Texture.md) to display on group. |
| content | Text, image, and tooltip for this group. |
| style | The style to use for background image and padding values. If left out, the background is transparent. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Begin a vertical control group.

All controls rendered inside this element will be placed vertically below each other. The group must be closed with a call to EndVertical.  
  
![](../../StaticFiles/ScriptRefImages/GUILayoutVertical.png)  
*Vertical Layout.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void OnGUI()
    {
        // Starts a vertical group
        GUILayout.BeginVertical("box");

        GUILayout.Button("I'm the top button");
        GUILayout.Button("I'm the bottom button");

        GUILayout.EndVertical();
    }
}
```
