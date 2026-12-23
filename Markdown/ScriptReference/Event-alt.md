---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-alt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-alt.html"
source_sha256: 862367e236084be5d082d0dacaa3bc7b9ff3e8a6b079787180b2d2dd6b3c1e7a
---

# [Event](Event.md).alt

## Declaration

```csharp
public bool alt;
```

### Description

Is Alt/Option key held down? (Read Only)

On Windows, this returns true if any Alt key is held down.   
On Mac, this returns true if any Option key is held down.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints Option or Alt key was pressed depending on the
    // platform where this script is running.
    void OnGUI()
    {
        Event e = Event.current;
        if (e.alt)
        {
            if (Application.platform == RuntimePlatform.OSXEditor)
            {
                Debug.Log("Option key was pressed");
            }
            else if (Application.platform == RuntimePlatform.WindowsEditor)
            {
                Debug.Log("Alt Key was pressed!");
            }
        }
    }
}
```
