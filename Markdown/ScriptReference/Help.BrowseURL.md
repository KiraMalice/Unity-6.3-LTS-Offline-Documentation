---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Help.BrowseURL.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Help.BrowseURL.html"
source_sha256: 8a95a38bf8786841f55f75fc21bba361284c5e5c076768f3b8910155758c480d
---

# [Help](Help.md).BrowseURL

## Declaration

```csharp
public static void BrowseURL(string url);
```

### Description

Open `url` in the default web browser.

![](../../StaticFiles/ScriptRefImages/QuickHelper.png)
  
*Editor Window that lets you load docs for any Selected GameObject.*

```csharp
using UnityEngine;
using UnityEditor;

// EditorScript that quickly searchs for a help page
// of the selected Object.
//
// If there is no page found on the Manual it opens the Unity forum.

class QuickHelper : EditorWindow
{
    Object source;

    [@MenuItem("Example/QuickHelper _h")]
    static void Init()
    {
        EditorWindow window = EditorWindow.GetWindowWithRect(typeof(QuickHelper), new Rect(0, 0, 165, 100));
        window.Show();
    }

    void OnGUI()
    {
        EditorGUILayout.BeginHorizontal();
        source = EditorGUILayout.ObjectField(source, typeof(Object));
        EditorGUILayout.EndHorizontal();

        if (GUILayout.Button("Search!"))
        {
            if (source == null)
            {
                this.ShowNotification(new GUIContent("No object selected for searching"));
            }
            else
            {
                if (Help.HasHelpForObject(source))
                {
                    Help.ShowHelpForObject(source);
                }
                else
                {
                    Help.BrowseURL("https://forum.unity3d.com/search.php");
                }
            }
        }
    }
}
```
