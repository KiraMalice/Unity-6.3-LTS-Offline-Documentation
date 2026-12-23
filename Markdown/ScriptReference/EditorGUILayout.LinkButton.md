---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.LinkButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.LinkButton.html"
source_sha256: 3fc975a86c687afd60fe15ffcb0e72e76c3e91c4de2293e84f2ec7f910af10db
---

# [EditorGUILayout](EditorGUILayout.md).LinkButton

## Declaration

```csharp
public static bool LinkButton(string label,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool LinkButton(GUIContent label,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Label of the link. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**bool**
`true` when the user clicks the link.

### Description

Make a clickable link label.

The label has an hyperlink style and returns true when clicked.

```csharp
using UnityEditor;
using UnityEngine;

class EditorGUILayoutLinkButton : EditorWindow
{
    [MenuItem("Examples/EditorGUILayoutLinkButton")]
    static void Init()
    {
        var window = GetWindow<EditorGUILayoutLinkButton>();
        window.Show();
    }

    void OnGUI()
    {
        if (EditorGUILayout.LinkButton("Link Button"))
            Debug.Log("Clicked");
    }
}
```
