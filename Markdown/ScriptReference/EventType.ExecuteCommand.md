---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EventType.ExecuteCommand.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EventType.ExecuteCommand.html"
source_sha256: 6015dc9f916280de1db14fcd47e5cc4944aa402d2cf6f36512dcb5d5a632ad72
---

# [EventType](EventType.md).ExecuteCommand

## Declaration

```csharp

```

### Description

Execute a special command (eg. copy & paste).

"Copy", "Cut", "Paste", "Delete", "FrameSelected", "Duplicate", "SelectAll" and so on.
Sent only in the editor.
Example. Checking that that a frame has the focus:

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        //implement frame selection
        Event e = Event.current;
        if (e.type == EventType.ExecuteCommand ||
            e.type == EventType.ValidateCommand)
        {
            if (Event.current.commandName == "FrameSelected")
                Debug.Log("frame selected");
        }
    }
}
```

Additional resources: [Event.commandName](Event-commandName.md), [EventType.ValidateCommand](EventType.ValidateCommand.md).
