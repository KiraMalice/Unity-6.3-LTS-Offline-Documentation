---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.DoubleField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.DoubleField.html"
source_sha256: bf753e9054278fa895df71825c481e36f32fec1bdaa4fb16e166036dcc5dcfa3
---

# [EditorGUILayout](EditorGUILayout.md).DoubleField

## Declaration

```csharp
public static double DoubleField(double value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static double DoubleField(double value,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static double DoubleField(string label,
double value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static double DoubleField(string label,
double value,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static double DoubleField(GUIContent label,
double value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static double DoubleField(GUIContent label,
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
The value entered by the user.

### Description

Make a text field for entering double values.

Additional resources: [FloatField](EditorGUILayout.FloatField.md), [IntField](EditorGUILayout.IntField.md), [LongField](EditorGUILayout.LongField.md).
