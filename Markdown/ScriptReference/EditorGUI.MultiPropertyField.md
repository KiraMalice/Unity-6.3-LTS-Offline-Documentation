---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.MultiPropertyField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.MultiPropertyField.html"
source_sha256: a814117b79be376324acd0847cbb1f6ac1c154ba65bb286bd171a104bc7cd653
---

# [EditorGUI](EditorGUI.md).MultiPropertyField

## Declaration

```csharp
public static void MultiPropertyField(Rect position,
GUIContent[] subLabels,
SerializedProperty valuesIterator,
GUIContent label);
```

## Declaration

```csharp
public static void MultiPropertyField(Rect position,
GUIContent[] subLabels,
SerializedProperty valuesIterator,
GUIContent label,
EditorGUI.PropertyVisibility visibility);
```

## Declaration

```csharp
public static void MultiPropertyField(Rect position,
GUIContent[] subLabels,
SerializedProperty valuesIterator);
```

## Declaration

```csharp
public static void MultiPropertyField(Rect position,
GUIContent[] subLabels,
SerializedProperty valuesIterator,
EditorGUI.PropertyVisibility visibility);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the multi-property field. |
| valuesIterator | The SerializedProperty of the first property to make a control for. |
| label | Optional label to use. If not specified the label of the property itself is used. Use GUIContent.none to not display a label at all. |
| subLabels | Array with small labels to show in front of each float field. There is room for one letter per field only. |
| visibility | Each SerializedProperty during iteration must have this visibility to be drawn. Use [EditorGUI.PropertyVisibility.All](EditorGUI.PropertyVisibility.All.md) to draw all SerializedProperties, regardless of its actual visibility. |

### Description

Makes a multi-control with several property fields in the same line.

The array of labels determine how many properties are shown. No more than 4 properties should be used. The displayed SerializedProperties must be consecutive. The one provided in the valuesIterator argument should be the first of them.
