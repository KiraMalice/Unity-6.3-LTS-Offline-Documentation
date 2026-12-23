---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-type.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-type.html"
source_sha256: 76b8fcc9e15ef9b2ec6d66ca6310079d2139739c4619f9060ee4520566efe849
---

# [Event](Event.md).type

## Declaration

```csharp
public EventType type;
```

### Description

The type of event.

Additional resources: [EventType](EventType.md), [GUI Scripting Guide](../Manual/GUIScriptingGuide.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints the current event detected.
    void OnGUI()
    {
        Debug.Log("Current event detected: " + Event.current.type);
    }
}
```
