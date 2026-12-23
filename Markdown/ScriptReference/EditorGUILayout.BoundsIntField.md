---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.BoundsIntField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.BoundsIntField.html"
source_sha256: ef7af5c1cfbed61fd9937e89094cf2ee405553c84842808c087b0bfcb26cb998
---

# [EditorGUILayout](EditorGUILayout.md).BoundsIntField

## Declaration

```csharp
public static BoundsInt BoundsIntField(BoundsInt value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static BoundsInt BoundsIntField(string label,
BoundsInt value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static BoundsInt BoundsIntField(GUIContent label,
BoundsInt value,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Make Position & Size field for entering a [Bounds](Bounds.md). |
| value | The value to edit. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**BoundsInt**
The value entered by the user.

### Description

Make Position & Size field for entering a [BoundsInt](BoundsInt.md).
