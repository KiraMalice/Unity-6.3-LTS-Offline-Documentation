---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.HorizontalScope-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.HorizontalScope-ctor.html"
source_sha256: c4785e55c59d6c50595538e003cfd5e4a0417d4b10a20545efa3003651cc2d0c
---

# GUILayout.HorizontalScope Constructor

## Declaration

```csharp
public GUILayout.HorizontalScope(params GUILayoutOption[] options);
```

## Declaration

```csharp
public GUILayout.HorizontalScope(GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public GUILayout.HorizontalScope(string text,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public GUILayout.HorizontalScope(Texture image,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public GUILayout.HorizontalScope(GUIContent content,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | Text to display on group. |
| image | [Texture](Texture.md) to display on group. |
| content | Text, image, and tooltip for this group. |
| style | The style to use for background image and padding values. If left out, the background is transparent. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Create a new HorizontalScope and begin the corresponding horizontal group.
