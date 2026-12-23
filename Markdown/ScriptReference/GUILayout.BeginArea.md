---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.BeginArea.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.BeginArea.html"
source_sha256: 88eac5e8f5ec689fad87db933d630d83109b44d5780dc628da1e41c6daf3aa91
---

# [GUILayout](GUILayout.md).BeginArea

## Declaration

```csharp
public static void BeginArea(Rect screenRect);
```

## Declaration

```csharp
public static void BeginArea(Rect screenRect,
string text);
```

## Declaration

```csharp
public static void BeginArea(Rect screenRect,
Texture image);
```

## Declaration

```csharp
public static void BeginArea(Rect screenRect,
GUIContent content);
```

## Declaration

```csharp
public static void BeginArea(Rect screenRect,
GUIStyle style);
```

## Declaration

```csharp
public static void BeginArea(Rect screenRect,
string text,
GUIStyle style);
```

## Declaration

```csharp
public static void BeginArea(Rect screenRect,
Texture image,
GUIStyle style);
```

## Declaration

```csharp
public static void BeginArea(Rect screenRect,
GUIContent content,
GUIStyle style);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | Optional text to display in the area. |
| image | Optional texture to display in the area. |
| content | Optional text, image and tooltip top display for this area. |
| style | The style to use. If left out, the empty [GUIStyle](GUIStyle.md) ([GUIStyle.none](GUIStyle-none.md)) is used, giving a transparent background. |

### Description

Begin a GUILayout block of GUI controls in a fixed screen area.

By default, any GUI controls made using GUILayout are placed in the top-left corner of the screen.
If you want to place a series of automatically laid out controls in an arbitrary area, use GUILayout.BeginArea to define a new area for the automatic layouting system to use.  
  
Additional resources: [EndArea](GUILayout.EndArea.md)  
  
![](../../StaticFiles/ScriptRefImages/GUILayoutArea.png)  
*Explained Area of the example.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void OnGUI()
    {
        // Starts an area to draw elements
        GUILayout.BeginArea(new Rect(10, 10, 100, 100));
        GUILayout.Button("Click me");
        GUILayout.Button("Or me");
        GUILayout.EndArea();
    }
}
```

This function is very useful when mixing GUILayout code. It must be matched with a call to EndArea. BeginArea / EndArea cannot be nested.
