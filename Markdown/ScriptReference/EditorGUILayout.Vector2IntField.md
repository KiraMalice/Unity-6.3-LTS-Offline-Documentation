---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.Vector2IntField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.Vector2IntField.html"
source_sha256: 55eb1ee0b8ddb45d6422e73a580a1765d6709f40c5821d9f495fd48fe65e03f3
---

# [EditorGUILayout](EditorGUILayout.md).Vector2IntField

## Declaration

```csharp
public static Vector2Int Vector2IntField(string label,
Vector2Int value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Vector2Int Vector2IntField(GUIContent label,
Vector2Int value,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Label to display above the field. |
| value | The value to edit. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**Vector2Int**
The value entered by the user.

### Description

Make an X & Y integer field for entering a [Vector2Int](Vector2Int.md).
