---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.CommandEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.CommandEvent.html"
source_sha256: 5451a9ea15aca8f8629c999257a2a27d2641de82383b29bfbfa27697a3990453
---

# [EditorGUIUtility](EditorGUIUtility.md).CommandEvent

## Declaration

```csharp
public static Event CommandEvent(string commandName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| commandName | The command to be sent. |

### Description

Creates an event that can be sent to another window.

```csharp
// Sends a paste event to an EditorWindow, as if Paste
// was selected from the Edit menu.

using UnityEngine;
using UnityEditor;

public class CommandEventExample : EditorWindow
{
    [MenuItem("Examples/CommandEvent example")]
    static void commandEventExample()
    {
        CommandEventExample window = EditorWindow.GetWindowWithRect<CommandEventExample>(new Rect(0, 0, 150, 40));
        window.Show();
    }

    void OnGUI()
    {
        if (GUILayout.Button("Paste"))
        {
            Event e = EditorGUIUtility.CommandEvent("Paste");
            EditorWindow ew = EditorWindow.GetWindow<CommandEventTest>(true);
            ew.SendEvent(e);
        }
    }
}
```

The script below receives the Paste message sent from
CommandEventExample above.

```csharp
using UnityEngine;
using UnityEditor;

public class CommandEventTest : EditorWindow
{
    private int eventCount = 0;

    [MenuItem("Examples/Example that receives a paste event")]
    static void test()
    {
        CommandEventTest window = EditorWindow.GetWindowWithRect<CommandEventTest>(new Rect(0, 0, 100, 40));
        window.Show();
    }

    void OnGUI()
    {
        EditorGUI.LabelField(new Rect(10, 10, 90, 30), "Paste: " + eventCount.ToString());

        if (Event.current.type == EventType.ExecuteCommand)
        {
            Event e = Event.current;
            if (e.commandName == "Paste")
            {
                eventCount = eventCount + 1;
            }
        }
    }
}
```
