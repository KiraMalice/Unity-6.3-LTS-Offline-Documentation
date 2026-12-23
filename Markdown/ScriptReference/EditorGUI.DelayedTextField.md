---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.DelayedTextField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.DelayedTextField.html"
source_sha256: 42c0984f3e45a69ccb52e64121eed4df00708fd62378fb2484bb2c5a91f69cd2
---

# [EditorGUI](EditorGUI.md).DelayedTextField

## Declaration

```csharp
public static string DelayedTextField(Rect position,
string text,
GUIStyle style = EditorStyles.textField);
```

## Declaration

```csharp
public static string DelayedTextField(Rect position,
string label,
string text,
GUIStyle style = EditorStyles.textField);
```

## Declaration

```csharp
public static string DelayedTextField(Rect position,
GUIContent label,
string text,
GUIStyle style = EditorStyles.textField);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the text field. |
| label | Optional label to display in front of the int field. |
| text | The value to edit. |
| style | Optional [GUIStyle](GUIStyle.md). |

### Returns

**string**
The value entered by the user. Note that the return value will not change until the user has pressed enter or focus is moved away from the text field.

### Description

Makes a delayed text field.

Similar to [EditorGUI.TextField](EditorGUI.TextField.md) but will not return the new value until the user has pressed enter or focus is moved away from the text field.

---

## Declaration

```csharp
public static void DelayedTextField(Rect position,
SerializedProperty property,
GUIContent label = null);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the text field. |
| property | The text property to edit. |
| label | Optional label to display in front of the int field. Pass [GUIContent.none](GUIContent-none.md) to hide label. |

### Description

Makes a delayed text field.

Similar to [EditorGUI.TextField](EditorGUI.TextField.md) but will not return the new value until the user has pressed enter or focus is moved away from the text field.
