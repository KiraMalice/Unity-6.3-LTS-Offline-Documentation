---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.BoundsField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.BoundsField.html"
source_sha256: f873036fb72af0061c0d0b30bf244a87667e231e8a3389eaaa1c3cbec3cc2732
---

# [EditorGUILayout](EditorGUILayout.md).BoundsField

## Declaration

```csharp
public static Bounds BoundsField(Bounds value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Bounds BoundsField(string label,
Bounds value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Bounds BoundsField(GUIContent label,
Bounds value,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Label to display above the field. |
| value | The value to edit. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**Bounds**
The value entered by the user.

### Description

Make Center & Extents field for entering a [Bounds](Bounds.md).
