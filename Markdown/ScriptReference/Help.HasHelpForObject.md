---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Help.HasHelpForObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Help.HasHelpForObject.html"
source_sha256: 75e619e85c11a098b17c2c68b7fffbfabc8e9a62410fb384088ba605c53587ae
---

# [Help](Help.md).HasHelpForObject

## Declaration

```csharp
public static bool HasHelpForObject(Object obj);
```

### Description

Is there a help page for this object?

Additional resources: [Help.ShowHelpForObject](Help.ShowHelpForObject.md), [Help.GetHelpURLForObject](Help.GetHelpURLForObject.md).  
  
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
                    Help.BrowseURL("http://forum.unity3d.com/search.php");
                }
            }
        }
    }
}
```
