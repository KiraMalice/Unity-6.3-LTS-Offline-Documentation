---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.ShowNotification.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.ShowNotification.html"
source_sha256: 122ee848c7d80d9c1f5c9b3e342314a2f00b03674bf45406fa60f9f80a95e8d9
---

# [EditorWindow](EditorWindow.md).ShowNotification

## Declaration

```csharp
public void ShowNotification(GUIContent notification);
```

### Parameters

| Parameter | Description |
| --- | --- |
| notification | The contents of the notification message. |
| fadeoutWait | The duration the notification is displayed. Measured in seconds. |

### Description

Show a notification message.

Displays notification message on the window. Unlike message boxes or log messages notification will fade out automatically after some time.
Call [RemoveNotification](EditorWindow.RemoveNotification.md) to remove it immediately.  
  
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
