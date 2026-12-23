---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EventType.ValidateCommand.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EventType.ValidateCommand.html"
source_sha256: c4ca5671f1d572b3bf1cde523601b86ccbb33e891c8e7e186f2d79a6209a4ef8
---

# [EventType](EventType.md).ValidateCommand

## Declaration

```csharp

```

### Description

Validates a special command (e.g. copy & paste).

"Copy", "Cut", "Paste", "Delete", "FrameSelected", "Duplicate", "SelectAll" and so on.
Sent only in the editor.  
  
Example: Make pasting work in current window or control:

```csharp
using UnityEngine;
using UnityEditor;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        //implement frame selection
        Event e = Event.current;
        if (e.type == EventType.ValidateCommand && e.commandName == "Paste")
        {
            Debug.Log("validate paste");
            e.Use(); // without this line we won't get ExecuteCommand
        }

        if (e.type == EventType.ExecuteCommand && e.commandName == "Paste")
        {
            Debug.Log("Pasting: " + EditorGUIUtility.systemCopyBuffer);
        }
    }
}
```

Additional resources: [EventType.ExecuteCommand](EventType.ExecuteCommand.md), [Event.commandName](Event-commandName.md).
