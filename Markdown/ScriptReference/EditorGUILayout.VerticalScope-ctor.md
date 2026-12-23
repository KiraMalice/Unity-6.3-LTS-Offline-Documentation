---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.VerticalScope-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.VerticalScope-ctor.html"
source_sha256: 93a95c39c9d0e2764e20247c1b190675428883e34851c810cc2b985f9abd3ed5
---

# EditorGUILayout.VerticalScope Constructor

## Declaration

```csharp
public EditorGUILayout.VerticalScope(params GUILayoutOption[] options);
```

## Declaration

```csharp
public EditorGUILayout.VerticalScope(GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| style | The style to use for background image and padding values. If left out, the background is transparent. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Create a new VerticalScope and begin the corresponding vertical group.
