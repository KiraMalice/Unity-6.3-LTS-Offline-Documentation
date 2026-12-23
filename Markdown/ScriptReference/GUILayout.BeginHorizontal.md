---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.BeginHorizontal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.BeginHorizontal.html"
source_sha256: 7b5c20febd3cb05549b87e6941736e4a92804e749c1a4e1054c9834064b183ce
---

# [GUILayout](GUILayout.md).BeginHorizontal

## Declaration

```csharp
public static void BeginHorizontal(params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void BeginHorizontal(GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void BeginHorizontal(string text,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void BeginHorizontal(Texture image,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void BeginHorizontal(GUIContent content,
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

Begin a Horizontal control group.

All controls rendered inside this element will be placed horizontally next to each other. The group must be closed with a call to EndHorizontal.  
  
![](../../StaticFiles/ScriptRefImages/GUILayoutHorizontal.png)  
*Horizontal Layout.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void OnGUI()
    {
        // Starts a horizontal group
        GUILayout.BeginHorizontal("box");

        GUILayout.Button("I'm the first button");
        GUILayout.Button("I'm to the right");

        GUILayout.EndHorizontal();
    }
}
```
