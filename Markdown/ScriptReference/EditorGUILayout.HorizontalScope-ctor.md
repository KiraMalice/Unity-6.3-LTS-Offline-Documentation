---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.HorizontalScope-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.HorizontalScope-ctor.html"
source_sha256: 5c81bfac585698aafdb15100cde5baa0c1665c91ac61ab43349e5a688cb937e9
---

# EditorGUILayout.HorizontalScope Constructor

## Declaration

```csharp
public EditorGUILayout.HorizontalScope(params GUILayoutOption[] options);
```

## Declaration

```csharp
public EditorGUILayout.HorizontalScope(GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| style | The style to use for background image and padding values. If left out, the background is transparent. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Create a new HorizontalScope and begin the corresponding horizontal group.
