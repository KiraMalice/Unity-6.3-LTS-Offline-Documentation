---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-commandName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-commandName.html"
source_sha256: 57d971b2c2fa03f3b95764dd43ef7c7db069a76ed99a7e4bc8920323fb0e2713
---

# [Event](Event.md).commandName

## Declaration

```csharp
public string commandName;
```

### Description

The name of an ExecuteCommand or ValidateCommand Event.

Available commands are:  
  
"Copy", "Cut", "Paste",
"Delete", "SoftDelete", "Duplicate",
"FrameSelected", "FrameSelectedWithLock",
"SelectAll", "Find" and "FocusProjectWindow".  
  
Sent only in the editor.  
  
Additional resources: [EventType.ExecuteCommand](EventType.ExecuteCommand.md), [EventType.ValidateCommand](EventType.ValidateCommand.md).

```csharp
using UnityEngine;

public class EventCmdNameExample : MonoBehaviour
{
    // Detects commands executed and prints them.
    void OnGUI()
    {
        Event e = Event.current;

        if (e.commandName != "")
            Debug.Log("Command recognized: " + e.commandName);
    }
}
```
