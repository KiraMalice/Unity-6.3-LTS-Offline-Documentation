---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.LongField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.LongField.html"
source_sha256: 9209711b38d3f0ec89ea9c2e14c6137a9e8662d97bbe8c9f0ee157fd93027b29
---

# [EditorGUI](EditorGUI.md).LongField

## Declaration

```csharp
public static long LongField(Rect position,
string label,
long value,
GUIStyle style = EditorStyles.numberField);
```

## Declaration

```csharp
public static long LongField(Rect position,
GUIContent label,
long value,
GUIStyle style = EditorStyles.numberField);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the long field. |
| label | Optional label to display in front of the long field. |
| value | The value to edit. |
| style | Optional [GUIStyle](GUIStyle.md). |

### Returns

**long**
The value entered by the user.

### Description

Makes a text field for entering long integers.

Additional resources: [IntField](EditorGUI.IntField.md), [FloatField](EditorGUI.FloatField.md), [DoubleField](EditorGUI.DoubleField.md).
