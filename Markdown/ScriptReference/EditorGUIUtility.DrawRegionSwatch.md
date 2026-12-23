---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.DrawRegionSwatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.DrawRegionSwatch.html"
source_sha256: 273b290e8fc684c458a0f70458fbaf647432df8090f43a8b8661f75ffde9ae1c
---

# [EditorGUIUtility](EditorGUIUtility.md).DrawRegionSwatch

## Declaration

```csharp
public static void DrawRegionSwatch(Rect position,
SerializedProperty property,
SerializedProperty property2,
Color color,
Color bgColor,
Rect curveRanges);
```

### Description

Draw swatch with a filled region between two SerializedProperty curves.

---

## Declaration

```csharp
public static void DrawRegionSwatch(Rect position,
AnimationCurve curve,
AnimationCurve curve2,
Color color,
Color bgColor,
Rect curveRanges);
```

### Description

Draw swatch with a filled region between two curves.
