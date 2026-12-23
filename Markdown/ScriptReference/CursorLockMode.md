---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CursorLockMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CursorLockMode.html"
source_sha256: a8a8b9cc7c0b29c6cc08257c50024bfb6fadc8d9328b1c9a75310ea5ca05e20d
---

# CursorLockMode

enumeration

## Declaration

```csharp

```

### Description

How the cursor should behave.

These are various modes that control the behaviour of the Cursor. A default cursor must be set in **PlayerSettings** > **Default Cursor**.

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

### Properties

| Property | Description |
| --- | --- |
| [None](CursorLockMode.None.md) | Cursor behavior is unmodified. |
| [Locked](CursorLockMode.Locked.md) | Locks the cursor to the center of the Game view. |
| [Confined](CursorLockMode.Confined.md) | Confine cursor to the game window. |
