---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.RectIntField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.RectIntField.html"
source_sha256: 5c0185e41d543b2bb4ac8a95bcf2aedffc6e15aea9cff642f7817e37f8badc72
---

# [EditorGUILayout](EditorGUILayout.md).RectIntField

## Declaration

```csharp
public static RectInt RectIntField(RectInt value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static RectInt RectIntField(string label,
RectInt value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static RectInt RectIntField(GUIContent label,
RectInt value,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Label to display above the field. |
| value | The value to edit. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**RectInt**
The value entered by the user.

### Description

Make an X, Y, W & H field for entering a [RectInt](RectInt.md).
