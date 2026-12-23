---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.DoubleField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.DoubleField.html"
source_sha256: 078e5532d05c22d71078ffb4d6528086d47b32d63d861f6d3b0399b2a71cc93e
---

# [EditorGUI](EditorGUI.md).DoubleField

## Declaration

```csharp
public static double DoubleField(Rect position,
double value,
GUIStyle style = EditorStyles.numberField);
```

## Declaration

```csharp
public static double DoubleField(Rect position,
string label,
double value,
GUIStyle style = EditorStyles.numberField);
```

## Declaration

```csharp
public static double DoubleField(Rect position,
GUIContent label,
double value,
GUIStyle style = EditorStyles.numberField);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the double field. |
| label | Optional label to display in front of the double field. |
| value | The value to edit. |
| style | Optional [GUIStyle](GUIStyle.md). |

### Returns

**double**
The value entered by the user.

### Description

Makes a text field for entering doubles.

Additional resources: [FloatField](EditorGUI.FloatField.md), [IntField](EditorGUI.IntField.md), [LongField](EditorGUI.LongField.md).
