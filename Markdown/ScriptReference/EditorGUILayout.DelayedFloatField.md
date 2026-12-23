---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.DelayedFloatField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.DelayedFloatField.html"
source_sha256: 6f639c6f0f77be39c09d36e3f736599d7b1d7039c408fec7c3d3612970c1d5ea
---

# [EditorGUILayout](EditorGUILayout.md).DelayedFloatField

## Declaration

```csharp
public static float DelayedFloatField(float value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static float DelayedFloatField(float value,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static float DelayedFloatField(string label,
float value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static float DelayedFloatField(string label,
float value,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static float DelayedFloatField(GUIContent label,
float value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static float DelayedFloatField(GUIContent label,
float value,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label to display in front of the float field. |
| value | The value to edit. |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**float**
The value entered by the user. Note that the return value will not change until the user has pressed enter or focus is moved away from the float field.

### Description

Make a delayed text field for entering floats.

Similar to [EditorGUILayout.FloatField](EditorGUILayout.FloatField.md) but will not return the new value until the user has pressed enter or focus is moved away from the float field.

---

## Declaration

```csharp
public static void DelayedFloatField(SerializedProperty property,
GUIContent label,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void DelayedFloatField(SerializedProperty property,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The float property to edit. |
| label | Optional label to display in front of the float field. Pass [GUIContent.none](GUIContent-none.md) to hide label. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Make a delayed text field for entering floats.

Similar to [EditorGUILayout.FloatField](EditorGUILayout.FloatField.md) but will not return the new value until the user has pressed enter or focus is moved away from the float field.
