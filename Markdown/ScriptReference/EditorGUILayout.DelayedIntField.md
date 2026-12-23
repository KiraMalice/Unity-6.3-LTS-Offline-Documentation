---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.DelayedIntField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.DelayedIntField.html"
source_sha256: ef8cb6b400d5f6bd0a3547b1a082e7a4bf208cd19d9105afc0b73b8b076d0568
---

# [EditorGUILayout](EditorGUILayout.md).DelayedIntField

## Declaration

```csharp
public static int DelayedIntField(int value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int DelayedIntField(int value,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int DelayedIntField(string label,
int value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int DelayedIntField(string label,
int value,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int DelayedIntField(GUIContent label,
int value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int DelayedIntField(GUIContent label,
int value,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label to display in front of the int field. |
| value | The value to edit. |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**int**
The value entered by the user. Note that the return value will not change until the user has pressed enter or focus is moved away from the int field.

### Description

Make a delayed text field for entering integers.

Similar to [EditorGUILayout.IntField](EditorGUILayout.IntField.md) but will not return the new value until the user has pressed enter or focus is moved away from the int field.

---

## Declaration

```csharp
public static void DelayedIntField(SerializedProperty property,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void DelayedIntField(SerializedProperty property,
GUIContent label,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The int property to edit. |
| label | Optional label to display in front of the int field. Pass [GUIContent.none](GUIContent-none.md) to hide label. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Make a delayed text field for entering integers.

Similar to [EditorGUILayout.IntField](EditorGUILayout.IntField.md) but will not return the new value until the user has pressed enter or focus is moved away from the int field.
