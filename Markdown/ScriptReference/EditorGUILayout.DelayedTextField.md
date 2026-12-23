---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.DelayedTextField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.DelayedTextField.html"
source_sha256: 962f85970fd96570dbc37fe74b0be26e3a2a7e66e76415fad2ec0d25c9b86929
---

# [EditorGUILayout](EditorGUILayout.md).DelayedTextField

## Declaration

```csharp
public static string DelayedTextField(string text,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string DelayedTextField(string text,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string DelayedTextField(string label,
string text,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string DelayedTextField(string label,
string text,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string DelayedTextField(GUIContent label,
string text,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static string DelayedTextField(GUIContent label,
string text,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label to display in front of the int field. |
| text | The text to edit. |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**string**
The value entered by the user. Note that the return value will not change until the user has pressed enter or focus is moved away from the text field.

### Description

Make a delayed text field.

Similar to [EditorGUILayout.TextField](EditorGUILayout.TextField.md) but will not return the new value until the user has pressed enter or focus is moved away from the text field.

---

## Declaration

```csharp
public static void DelayedTextField(SerializedProperty property,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void DelayedTextField(SerializedProperty property,
GUIContent label,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The text property to edit. |
| label | Optional label to display in front of the int field. Pass [GUIContent.none](GUIContent-none.md) to hide label. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Make a delayed text field.

Similar to [EditorGUILayout.TextField](EditorGUILayout.TextField.md) but will not return the new value until the user has pressed enter or focus is moved away from the text field.
