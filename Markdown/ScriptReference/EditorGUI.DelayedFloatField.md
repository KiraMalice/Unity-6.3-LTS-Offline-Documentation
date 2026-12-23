---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.DelayedFloatField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.DelayedFloatField.html"
source_sha256: 61ad624e60e35d9075827a1bc89984e22520bfdb25d0b6bb1341d914a5f2d5ac
---

# [EditorGUI](EditorGUI.md).DelayedFloatField

## Declaration

```csharp
public static float DelayedFloatField(Rect position,
float value,
GUIStyle style = EditorStyles.numberField);
```

## Declaration

```csharp
public static float DelayedFloatField(Rect position,
string label,
float value,
GUIStyle style = EditorStyles.numberField);
```

## Declaration

```csharp
public static float DelayedFloatField(Rect position,
GUIContent label,
float value,
GUIStyle style = EditorStyles.numberField);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the float field. |
| label | Optional label to display in front of the float field. |
| value | The value to edit. |
| style | Optional [GUIStyle](GUIStyle.md). |

### Returns

**float**
The value entered by the user. Note that the return value will not change until the user has pressed enter or focus is moved away from the float field.

### Description

Makes a delayed text field for entering floats.

Similar to [EditorGUI.FloatField](EditorGUI.FloatField.md) but will not return the new value until the user has pressed enter or focus is moved away from the float field.

---

## Declaration

```csharp
public static void DelayedFloatField(Rect position,
SerializedProperty property,
GUIContent label = null);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the float field. |
| property | The float property to edit. |
| label | Optional label to display in front of the float field. Pass [GUIContent.none](GUIContent-none.md) to hide label. |

### Description

Makes a delayed text field for entering floats.

Similar to [EditorGUI.FloatField](EditorGUI.FloatField.md) but will not return the new value until the user has pressed enter or focus is moved away from the float field.
