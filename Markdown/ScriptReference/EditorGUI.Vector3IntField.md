---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.Vector3IntField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.Vector3IntField.html"
source_sha256: 4b32b82ee827829197109bfb4ce1b82937668d38596051da52e90f248bbd6a89
---

# [EditorGUI](EditorGUI.md).Vector3IntField

## Declaration

```csharp
public static Vector3Int Vector3IntField(Rect position,
string label,
Vector3Int value);
```

## Declaration

```csharp
public static Vector3Int Vector3IntField(Rect position,
GUIContent label,
Vector3Int value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the field. |
| label | Label to display above the field. |
| value | The value to edit. |

### Returns

**Vector3Int**
The value entered by the user.

### Description

Makes an X, Y, and Z integer field for entering a [Vector3Int](Vector3Int.md).
