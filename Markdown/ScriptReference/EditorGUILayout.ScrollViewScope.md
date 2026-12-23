---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.ScrollViewScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.ScrollViewScope.html"
source_sha256: 4999fe74dcb02c8c25ca163fc3c5654fec4f89d530c4f8785c102f0e89d5bef5
---

# ScrollViewScope

class in
UnityEditor

## Declaration

```csharp

```

### Description

Disposable helper class for managing [BeginScrollView](EditorGUILayout.BeginScrollView.md) / [EndScrollView](EditorGUILayout.EndScrollView.md).

These work just like [ScrollViewScope](GUILayout.ScrollViewScope.md) but feel more application-like and should be used in the editor  
  
![](../../StaticFiles/ScriptRefImages/BeginEndScrollView.png)  
*Label inside a scroll view.*

```csharp
using UnityEngine;
using UnityEditor;

// Simple Editor Window that creates a scroll view with a Label inside
class BeginEndScrollView : EditorWindow
{
    Vector2 scrollPos;
    string t = "This is a string inside a Scroll view!";

    [MenuItem("Examples/Write text on ScrollView")]
    static void Init()
    {
        var window = GetWindow<BeginEndScrollView>();
        window.Show();
    }

    void OnGUI()
    {
        using (var h = new EditorGUILayout.HorizontalScope())
        {
            using (var scrollView = new EditorGUILayout.ScrollViewScope(scrollPos, GUILayout.Width(100), GUILayout.Height(100)))
            {
                scrollPos = scrollView.scrollPosition;
                GUILayout.Label(t);
            }
            if (GUILayout.Button("Add More Text", GUILayout.Width(100), GUILayout.Height(100)))
                t += " \nAnd this is more text!";
        }
        if (GUILayout.Button("Clear"))
            t = "";
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [handleScrollWheel](EditorGUILayout.ScrollViewScope-handleScrollWheel.md) | Whether this ScrollView should handle scroll wheel events. (default: true). |
| [scrollPosition](EditorGUILayout.ScrollViewScope-scrollPosition.md) | The modified scrollPosition. Feed this back into the variable you pass in, as shown in the example. |

### Constructors

| Constructor | Description |
| --- | --- |
| [EditorGUILayout.ScrollViewScope](EditorGUILayout.ScrollViewScope-ctor.md) | Create a new ScrollViewScope and begin the corresponding ScrollView. |
