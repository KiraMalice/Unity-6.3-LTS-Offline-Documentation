---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-command.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-command.html"
source_sha256: 75ae0a3711507bb653a4e25dc4708b9e237adf6b1070bfa5d7a8ac30f82d914f
---

# [Event](Event.md).command

## Declaration

```csharp
public bool command;
```

### Description

Is Command/Windows key held down? (Read Only)

On Windows, this returns true if any Windows key is held down.   
On Mac, this returns true if any Command key is held down.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints Command/Windows key was pressed depending on the
    // platform where this script is running.
    void OnGUI()
    {
        Event e = Event.current;
        if (e.command)
        {
            if (Application.platform == RuntimePlatform.OSXEditor)
            {
                Debug.Log("Command key was pressed");
            }
            else if (Application.platform == RuntimePlatform.WindowsEditor)
            {
                Debug.Log("Windows Key was pressed!");
            }
        }
    }
}
```
