---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.LongField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.LongField.html"
source_sha256: dee3c8b7f40e9328ec3d75e1846f9931a7f4571fc4dfd504fba04cc25b50f108
---

# [EditorGUILayout](EditorGUILayout.md).LongField

## Declaration

```csharp
public static long LongField(long value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static long LongField(long value,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static long LongField(string label,
long value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static long LongField(string label,
long value,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static long LongField(GUIContent label,
long value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static long LongField(GUIContent label,
long value,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label to display in front of the long field. |
| value | The value to edit. |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**long**
The value entered by the user.

### Description

Make a text field for entering long integers.

Additional resources: [IntField](EditorGUILayout.IntField.md), [FloatField](EditorGUILayout.FloatField.md), [DoubleField](EditorGUILayout.DoubleField.md).
