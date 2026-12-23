---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-unloading.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-unloading.html"
source_sha256: b8fc756a8636d41bb954747f1d56afb789bddc4d67d9697fbe1f35f0247740fd
---

# [Application](Application.md).unloading

## Declaration

```csharp

```

### Description

Unity raises this event when the Player is unloading.

Add an event handler to this event if you want to trigger events to [Application.Unload](Application.Unload.md) calls. The event is raised after a call to [Application.Unload](Application.Unload.md) is made, right before the unloading starts.  
  
**Note:** The `Application.unloading` event is only supported on iOS, Android, and Universal Windows Platform.

```csharp
using UnityEngine;
using System.Collections;

// Unload Unity when the user clicks the button. Exit is not applied to the application.

public class ExampleClass : MonoBehaviour
{
    void OnGUI()
    {
        if (GUI.Button(new Rect(10, 10, 200, 75), "Unload"))
            Application.Unload();
    }

    static void OnUnload()
    {
        Debug.Log("Unloading the Player");
    }

    [RuntimeInitializeOnLoadMethod]
    static void RunOnStart()
    {
        Application.unloading += OnUnload;
    }
}
```

Additional resources: [Application.Unload](Application.Unload.md).
