---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.RenderingLayerMaskField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.RenderingLayerMaskField.html"
source_sha256: 34cda1f02a25e9e0c42d2c1b9aee9685ff75ac5e58432dd465eaf8be99a2d08d
---

# [EditorGUILayout](EditorGUILayout.md).RenderingLayerMaskField

## Declaration

```csharp
public static RenderingLayerMask RenderingLayerMaskField(string label,
RenderingLayerMask layers,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static RenderingLayerMask RenderingLayerMaskField(string label,
RenderingLayerMask layers,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static RenderingLayerMask RenderingLayerMaskField(GUIContent label,
RenderingLayerMask layers,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static RenderingLayerMask RenderingLayerMaskField(GUIContent label,
RenderingLayerMask layers,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label in front of the field. |
| layers | The layer shown in the field. |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**RenderingLayerMask**
The Rendering Layer selected by the User.

### Description

Makes a layer selection field.

---

## Declaration

```csharp
public static uint RenderingLayerMaskField(string label,
uint layers,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static uint RenderingLayerMaskField(string label,
uint layers,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static uint RenderingLayerMaskField(GUIContent label,
uint layers,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static uint RenderingLayerMaskField(GUIContent label,
uint layers,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label in front of the field. |
| layers | Value which represents [RenderingLayerMask](RenderingLayerMask.md). |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**uint**
The Rendering Layer selected by the User and returned as uint.

### Description

Makes a layer selection field.

---

## Declaration

```csharp
public static void RenderingLayerMaskField(GUIContent label,
SerializedProperty property,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label in front of the field. |
| property | Serialized property which contains [RenderingLayerMask](RenderingLayerMask.md) struct. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Makes a layer selection field.
