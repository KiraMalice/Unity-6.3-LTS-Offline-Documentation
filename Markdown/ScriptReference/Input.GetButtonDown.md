---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input.GetButtonDown.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input.GetButtonDown.html"
source_sha256: 9ef78611ac53a0a8c081dc0ce86e43c0903f6a958ee139ac36b8465e45459bd4
---

# [Input](Input.md).GetButtonDown

## Declaration

```csharp
public static bool GetButtonDown(string buttonName);
```

### Description

Returns true during the frame the user pressed down the virtual button identified by `buttonName`.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
Call this function from the [MonoBehaviour.Update](MonoBehaviour.Update.md) function, since the state gets reset each frame.
It will not return true until the user has released the key and pressed it again.  
  
Use this only when implementing action like events IE: shooting a weapon.  
Use [Input.GetAxis](Input.GetAxis.md) for any kind of movement behaviour.  
  
To edit, set up, or remove buttons and their names (such as "Fire1"):
1. Go to **Edit** > **Project Settings** > **Input Manager** to bring up the Input Manager.
2. Expand **Axis** by clicking the arrow next to it. This shows the list of the current buttons you have. You can use one of these as the parameter "buttonName".
3. Expand one of the items in the list to access and change aspects such as the button's name and the key, joystick or mouse movement that triggers it.
4. For more information about buttons, see the [Input Manager](../Manual/class-InputManager.md) page.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public GameObject projectile;
    void Update()
    {
        if (Input.GetButtonDown("Fire1"))
            Instantiate(projectile, transform.position, transform.rotation);
    }
}
```
