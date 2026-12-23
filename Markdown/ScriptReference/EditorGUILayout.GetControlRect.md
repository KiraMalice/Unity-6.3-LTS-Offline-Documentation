---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.GetControlRect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.GetControlRect.html"
source_sha256: ae5830f29bb92f05d1e9c0181a81338878e6b6392431127a69bfd1f9885ac41c
---

# [EditorGUILayout](EditorGUILayout.md).GetControlRect

## Declaration

```csharp
public static Rect GetControlRect(params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Rect GetControlRect(bool hasLabel,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Rect GetControlRect(bool hasLabel,
float height,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Rect GetControlRect(bool hasLabel,
float height,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| hasLabel | Optional boolean to specify if the control has a label. Default is true. |
| height | The height in pixels of the control. Default is [EditorGUIUtility.singleLineHeight](EditorGUIUtility-singleLineHeight.md). |
| style | Optional [GUIStyle](GUIStyle.md) to use for the control. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`. Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Get a rect for an Editor control.

When creating a new Editor control it is a sound design to implement the actual control without relying on GUILayout and instead have the control take a [Rect](Rect.md) as parameter, similar to the controls in the [EditorGUI](EditorGUI.md) class. This ensures the control can also be used in for example a [PropertyDrawer](PropertyDrawer.md), which does not allow GUILayout.  
  
Once a non-layout version of the control is implemented, a layout version can easily be made as well, which simply calls into the non-layout version. In order to get a rect fitting for the control, the GetControlRect function can be used.
