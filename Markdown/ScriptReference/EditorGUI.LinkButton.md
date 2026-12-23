---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.LinkButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.LinkButton.html"
source_sha256: 9876aa5ea57ec790c17d7a9bc14277cffbf0020123a3737f0106633600cec84f
---

# [EditorGUI](EditorGUI.md).LinkButton

## Declaration

```csharp
public static bool LinkButton(Rect position,
string label);
```

## Declaration

```csharp
public static bool LinkButton(Rect position,
GUIContent label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the control. The underline is done with the bottom border so set the size accordingly. |
| label | Label of the link. |

### Returns

**bool**
`true` when the user clicks the link.

### Description

Make a clickable link label.

The label has an hyperlink style and returns true when clicked.

```csharp
using UnityEditor;
using UnityEngine;


class EditorGUILinkButton : EditorWindow
{
    [MenuItem("Examples/EditorGUILinkButton")]
    static void Init()
    {
        var window = GetWindow<EditorGUILinkButton>();
        window.Show();
    }

    void OnGUI()
    {
        var label = new GUIContent("Link Button");
        var size = EditorStyles.linkLabel.CalcSize(label);
        if (EditorGUI.LinkButton(new Rect(50, 50, size.x, size.y), label))
            Debug.Log("Clicked");
    }
}
```
