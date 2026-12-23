---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.RemoveNotification.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.RemoveNotification.html"
source_sha256: 2771d8e401c08b68f0c95c974bb9648afafe5389370dc49b043d97175c0f25ef
---

# [EditorWindow](EditorWindow.md).RemoveNotification

## Declaration

```csharp
public void RemoveNotification();
```

### Description

Stop showing notification message.

Notification message fades away automatically after some time. This function will remove it immediately.  
  
![](../../StaticFiles/ScriptRefImages/ShowRemoveNotification.png)  
*Show a notification in an editor window.*

```csharp
// Simple example that shows a notification message
// that the user has typed.

using UnityEditor;
using UnityEngine;
using UnityEngine.Playables;
using UnityEngine.UIElements;

public class NotificationWindow : EditorWindow
{

    string notification = "This is a notification";

    [MenuItem("Examples/Notification Window")]
    public static void ShowExample()
    {
        NotificationWindow wnd = GetWindow<NotificationWindow>();
        wnd.titleContent = new GUIContent("Notification Window");
    }

    public void CreateGUI()
    {
        // Create button to show notification
        Button showNotification = new Button();
        showNotification.text = "Show!";
        showNotification.clicked += () =>
        {
            this.ShowNotification(new GUIContent(notification));
        };

        rootVisualElement.Add(showNotification);

        // Create button to remove notification
        Button removeNotification = new Button();
        removeNotification.text = "Remove!";
        removeNotification.clicked += () =>
        {
            this.RemoveNotification();
        };

        rootVisualElement.Add(removeNotification);
    }
}
```
