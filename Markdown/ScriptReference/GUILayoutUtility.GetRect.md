---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayoutUtility.GetRect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayoutUtility.GetRect.html"
source_sha256: ddbbb9e4c17da3d4650c34af2d8e87a31d4eda6fb91f821f867151bdddb881b7
---

# [GUILayoutUtility](GUILayoutUtility.md).GetRect

## Declaration

```csharp
public static Rect GetRect(GUIContent content,
GUIStyle style);
```

## Declaration

```csharp
public static Rect GetRect(GUIContent content,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| content | The content to make room for displaying. |
| style | The [GUIStyle](GUIStyle.md) to layout for. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**Rect**
A rectangle that is large enough to contain content when rendered in style.

### Description

Reserve layout space for a rectangle for displaying some contents with a specific style.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    // Shows the button rect properties in a label when the mouse is over it
    GUIContent buttonText = new GUIContent("some button");
    GUIStyle buttonStyle = GUIStyle.none;

    void OnGUI()
    {
        Rect rt = GUILayoutUtility.GetRect(buttonText, buttonStyle);
        if (rt.Contains(Event.current.mousePosition))
        {
            GUI.Label(new Rect(0, 20, 200, 70), "PosX: " + rt.x + "\nPosY: " + rt.y +
                "\nWidth: " + rt.width + "\nHeight: " + rt.height);
        }
        GUI.Button(rt, buttonText, buttonStyle);
    }
}
```

---

## Declaration

```csharp
public static Rect GetRect(float width,
float height);
```

## Declaration

```csharp
public static Rect GetRect(float width,
float height,
GUIStyle style);
```

## Declaration

```csharp
public static Rect GetRect(float width,
float height,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Rect GetRect(float width,
float height,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | The width of the area you want. |
| height | The height of the area you want. |
| style | An optional [GUIStyle](GUIStyle.md) to layout for. If specified, the style's `padding` value will be added to your sizes & its `margin` value will be used for spacing. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**Rect**
The rectangle to put your control in.

### Description

Reserve layout space for a rectangle with a fixed content area.

---

## Declaration

```csharp
public static Rect GetRect(float minWidth,
float maxWidth,
float minHeight,
float maxHeight);
```

## Declaration

```csharp
public static Rect GetRect(float minWidth,
float maxWidth,
float minHeight,
float maxHeight,
GUIStyle style);
```

## Declaration

```csharp
public static Rect GetRect(float minWidth,
float maxWidth,
float minHeight,
float maxHeight,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Rect GetRect(float minWidth,
float maxWidth,
float minHeight,
float maxHeight,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| minWidth | The minimum width of the area passed back. |
| maxWidth | The maximum width of the area passed back. |
| minHeight | The minimum width of the area passed back. |
| maxHeight | The maximum width of the area passed back. |
| style | An optional style. If specified, the style's `padding` value will be added to the sizes requested & the style's `margin` values will be used for spacing. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**Rect**
A rectangle with size between minWidth & maxWidth on both axes.

### Description

Reserve layout space for a flexible rect.

The rectangle's size will be between the min & max values.
