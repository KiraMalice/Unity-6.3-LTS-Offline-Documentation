---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cursor-visible.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cursor-visible.html"
source_sha256: 5671dde21a567035ea9c0323761ab0401792d8d630763d269705179e9d1722c7
---

# [Cursor](Cursor.md).visible

## Declaration

```csharp
public static bool visible;
```

### Description

Determines whether the hardware pointer is visible or not.

Set this to true to reveal the cursor. Set it to false to hide the cursor. Note that in [CursorLockMode.Locked](CursorLockMode.Locked.md) mode, the cursor is invisible regardless of the value of this property.

```csharp
using UnityEngine;
using System.Collections;

public class CursorScript : MonoBehaviour
{
    // Use this for initialization
    void Start()
    {
        //Set Cursor to not be visible
        Cursor.visible = false;
    }
}
```
