---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.VerticalScope-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.VerticalScope-ctor.html"
source_sha256: 93fbf97f88ececd13ac518640d8f270d54fda126b9606e6c3e844fbcbaf73768
---

# GUILayout.VerticalScope Constructor

## Declaration

```csharp
public GUILayout.VerticalScope(params GUILayoutOption[] options);
```

## Declaration

```csharp
public GUILayout.VerticalScope(GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public GUILayout.VerticalScope(string text,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public GUILayout.VerticalScope(Texture image,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public GUILayout.VerticalScope(GUIContent content,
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

Create a new VerticalScope and begin the corresponding vertical group.
