---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.DelayedDoubleField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.DelayedDoubleField.html"
source_sha256: 7159918ac5a47aab2450005cb231dcebad246aa7e04d35dab10298197d3b2fc7
---

# [EditorGUILayout](EditorGUILayout.md).DelayedDoubleField

## Declaration

```csharp
public static double DelayedDoubleField(double value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static double DelayedDoubleField(double value,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static double DelayedDoubleField(string label,
double value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static double DelayedDoubleField(string label,
double value,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static double DelayedDoubleField(GUIContent label,
double value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static double DelayedDoubleField(GUIContent label,
double value,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label to display in front of the double field. |
| value | The value to edit. |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**double**
The value entered by the user. Note that the return value will not change until the user has pressed enter or focus is moved away from the double field.

### Description

Make a delayed text field for entering doubles.

Similar to [EditorGUILayout.DoubleField](EditorGUILayout.DoubleField.md) but will not return the new value until the user has pressed enter or focus is moved away from the double field.

---

## Declaration

```csharp

```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The double property to edit. |
| label | Optional label to display in front of the double field. Pass [GUIContent.none](GUIContent-none.md) to hide label. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Make a delayed text field for entering doubles.

Similar to [EditorGUILayout.DoubleField](EditorGUILayout.DoubleField.md) but will not return the new value until the user has pressed enter or focus is moved away from the double field.
