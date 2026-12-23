---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI-actionKey.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI-actionKey.html"
source_sha256: a7b39c1588528bb347753919a647f5b21f2d80e5e14752830325e7badd48911f
---

# [EditorGUI](EditorGUI.md).actionKey

## Declaration

```csharp
public static bool actionKey;
```

### Description

Is the platform-dependent "action" modifier key held down? (Read Only)

The key is Command on macOS, Control on Windows.  
  
![](../../StaticFiles/ScriptRefImages/EditorGUIActionKey.png)  
*Action Key usage, key not pressed/key pressed.*

```csharp
using UnityEngine;
using UnityEditor;


// Shows a password field with some "hidden" text.
// When the user presses the action key the password field becomes a text field.

class EditorGUIActionKey : EditorWindow
{
    string text = "This is some text";

    [MenuItem("Examples/Show Hide password")]
    static void Init()
    {
        var window = GetWindow<EditorGUIActionKey>();
        window.position = new Rect(0, 0, 250, 60);
        window.Show();
    }

    void OnGUI()
    {
        // Show the contents
        if (EditorGUI.actionKey)
        {
            text = EditorGUI.TextField(new Rect(0, 5, 245, 20), "Shown  Text:", text);
        }
        else
        {
            // show the pasword field
            text = EditorGUI.PasswordField(new Rect(0, 5, 245, 20), "Hidden Text:", text);
        }
        if (GUI.Button(new Rect(0, 30, 250, 20), "Close"))
            this.Close();
    }

    void OnInspectorUpdate()
    {
        Repaint();
    }
}
```
