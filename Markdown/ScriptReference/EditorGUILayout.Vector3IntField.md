---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.Vector3IntField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.Vector3IntField.html"
source_sha256: 194273151388274fac7ee183b1755e270684dcece0028e397c5b701157e9745d
---

# [EditorGUILayout](EditorGUILayout.md).Vector3IntField

## Declaration

```csharp
public static Vector3Int Vector3IntField(string label,
Vector3Int value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Vector3Int Vector3IntField(GUIContent label,
Vector3Int value,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Label to display above the field. |
| value | The value to edit. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**Vector3Int**
The value entered by the user.

### Description

Make an X, Y & Z integer field for entering a [Vector3Int](Vector3Int.md).
