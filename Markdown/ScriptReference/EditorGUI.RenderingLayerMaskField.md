---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.RenderingLayerMaskField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.RenderingLayerMaskField.html"
source_sha256: 40919423b813d96663cff95c82db49adfa4c177a46a3ec8a40d85e62141461f4
---

# [EditorGUI](EditorGUI.md).RenderingLayerMaskField

## Declaration

```csharp
public static void RenderingLayerMaskField(Rect position,
string label,
SerializedProperty property);
```

## Declaration

```csharp
public static void RenderingLayerMaskField(Rect position,
GUIContent label,
SerializedProperty property);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for field. |
| label | Optional label in front of the field. |
| property | Serialized property which contains [RenderingLayerMask](RenderingLayerMask.md) struct. |

### Description

Makes a rendering layer selection field.

---

## Declaration

```csharp
public static RenderingLayerMask RenderingLayerMaskField(Rect position,
string label,
RenderingLayerMask layers);
```

## Declaration

```csharp
public static RenderingLayerMask RenderingLayerMaskField(Rect position,
string label,
RenderingLayerMask layers,
GUIStyle style);
```

## Declaration

```csharp
public static RenderingLayerMask RenderingLayerMaskField(Rect position,
GUIContent label,
RenderingLayerMask layers);
```

## Declaration

```csharp
public static RenderingLayerMask RenderingLayerMaskField(Rect position,
GUIContent label,
RenderingLayerMask layers,
GUIStyle style);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for field. |
| label | Optional label in front of the field. |
| layers | Value which represents [RenderingLayerMask](RenderingLayerMask.md). |
| style | Optional [GUIStyle](GUIStyle.md). |

### Returns

**RenderingLayerMask**
The Rendering Layer selected by the User.

### Description

Makes a rendering layer selection field.
