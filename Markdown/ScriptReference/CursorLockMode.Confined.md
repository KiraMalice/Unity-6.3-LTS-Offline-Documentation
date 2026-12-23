---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CursorLockMode.Confined.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CursorLockMode.Confined.html"
source_sha256: 9015fb77a0121b71661153b6d51d410a9c1a2f5246fcd34e2351f0877c0428a0
---

# [CursorLockMode](CursorLockMode.md).Confined

## Declaration

```csharp

```

### Description

Confine cursor to the game window.

Note that confined cursor lock mode is only supported on the standalone player platform on Windows and Linux. Confined cursor lock mode is not supported on MacOS or Android.

```csharp
//This script makes Buttons that control the Cursor's lock state. Note that the Confined mode only works on Windows and Linux Standalone platform build.

using UnityEngine;

public class Example : MonoBehaviour
{
    void Update()
    {
        //Press the space bar to apply no locking to the Cursor
        if (Input.GetKey(KeyCode.Space))
            Cursor.lockState = CursorLockMode.None;
    }

    void OnGUI()
    {
        //Press this button to lock the Cursor
        if (GUI.Button(new Rect(0, 0, 100, 50), "Lock Cursor"))
        {
            Cursor.lockState = CursorLockMode.Locked;
        }

        //Press this button to confine the Cursor within the screen
        if (GUI.Button(new Rect(125, 0, 100, 50), "Confine Cursor"))
        {
            Cursor.lockState = CursorLockMode.Confined;
        }
    }
}
```
