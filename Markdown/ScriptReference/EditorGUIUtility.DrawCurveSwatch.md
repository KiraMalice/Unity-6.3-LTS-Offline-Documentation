---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.DrawCurveSwatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.DrawCurveSwatch.html"
source_sha256: 38b8015c9a4255a081fa30ba88334e9b53a1b62de6a2ee35d3773eb37465d426
---

# [EditorGUIUtility](EditorGUIUtility.md).DrawCurveSwatch

## Declaration

```csharp
public static void DrawCurveSwatch(Rect position,
AnimationCurve curve,
SerializedProperty property,
Color color,
Color bgColor);
```

## Declaration

```csharp
public static void DrawCurveSwatch(Rect position,
AnimationCurve curve,
SerializedProperty property,
Color color,
Color bgColor,
Rect curveRanges);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The rectangle to draw the color swatch within. |
| curve | The curve to draw. |
| property | The curve to draw as a SerializedProperty. |
| color | The color to draw the curve with. |
| bgColor | The color to draw the background with. |
| curveRanges | Optional parameter to specify the range of the curve which should be included in swatch. |

### Description

Draw a curve swatch.

Pass in the curve to draw either with the curve parameter or with the property parameter.
