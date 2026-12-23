---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.DelayedDoubleField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.DelayedDoubleField.html"
source_sha256: ed46c63f69d78294c9d7336feb54a9dc1b2772a4060e8705b4887b7955ba7a59
---

# [EditorGUI](EditorGUI.md).DelayedDoubleField

## Declaration

```csharp
public static double DelayedDoubleField(Rect position,
double value,
GUIStyle style = EditorStyles.numberField);
```

## Declaration

```csharp
public static double DelayedDoubleField(Rect position,
string label,
double value,
GUIStyle style = EditorStyles.numberField);
```

## Declaration

```csharp
public static double DelayedDoubleField(Rect position,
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
The value entered by the user. Note that the return value will not change until the user has pressed enter or focus is moved away from the double field.

### Description

Makes a delayed text field for entering doubles.

Similar to [EditorGUI.DoubleField](EditorGUI.DoubleField.md) but will not return the new value until the user has pressed enter or focus is moved away from the double field.

---

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the double field. |
| property | The double property to edit. |
| label | Optional label to display in front of the double field. Pass [GUIContent.none](GUIContent-none.md) to hide label. |

### Description

Makes a delayed text field for entering doubles.

Similar to [EditorGUI.DoubleField](EditorGUI.DoubleField.md) but will not return the new value until the user has pressed enter or focus is moved away from the double field.
