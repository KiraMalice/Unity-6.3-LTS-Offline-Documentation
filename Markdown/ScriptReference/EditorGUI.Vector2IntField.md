---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.Vector2IntField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.Vector2IntField.html"
source_sha256: a5677e7a336504f366db2ceceac63dbece4ef405945734d163e609a65484454b
---

# [EditorGUI](EditorGUI.md).Vector2IntField

## Declaration

```csharp
public static Vector2Int Vector2IntField(Rect position,
string label,
Vector2Int value);
```

## Declaration

```csharp
public static Vector2Int Vector2IntField(Rect position,
GUIContent label,
Vector2Int value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the field. |
| label | Label to display above the field. |
| value | The value to edit. |

### Returns

**Vector2Int**
The value entered by the user.

### Description

Makes an X and Y integer field for entering a [Vector2Int](Vector2Int.md).
