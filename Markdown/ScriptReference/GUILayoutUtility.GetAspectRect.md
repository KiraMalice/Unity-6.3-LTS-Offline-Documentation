---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayoutUtility.GetAspectRect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayoutUtility.GetAspectRect.html"
source_sha256: def075358e345695f486f8cdc8c87a4885a28253478cde79420e5cdda4e95d7b
---

# [GUILayoutUtility](GUILayoutUtility.md).GetAspectRect

## Declaration

```csharp
public static Rect GetAspectRect(float aspect);
```

## Declaration

```csharp
public static Rect GetAspectRect(float aspect,
GUIStyle style);
```

## Declaration

```csharp
public static Rect GetAspectRect(float aspect,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Rect GetAspectRect(float aspect,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| aspect | The aspect ratio of the element (width / height). |
| style | An optional style. If specified, the style's `padding` value will be added to the sizes of the returned rectangle & the style's `margin` values will be used for spacing. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**Rect**
The rect for the control.

### Description

Reserve layout space for a rectangle with a specific aspect ratio.
