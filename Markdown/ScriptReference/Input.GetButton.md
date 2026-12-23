---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input.GetButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input.GetButton.html"
source_sha256: 4d383d8fc1cf0a6952fb8f599ac740fcb713b5f9f66b3c62399e078fdfb10c65
---

# [Input](Input.md).GetButton

## Declaration

```csharp
public static bool GetButton(string buttonName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buttonName | The name of the button such as Jump. |

### Returns

**bool**
True when an axis has been pressed and not released.

### Description

Returns true while the virtual button identified by `buttonName` is held down.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
Think auto fire - this will return true as long as the button is held down.
Use this only when implementing events that trigger an action, eg, shooting a weapon.
The `buttonName` argument will normally be one of the names in [InputManager](../Manual/class-InputManager.md) such as Jump or
Fire1. [GetButton](Input.GetButton.md) will return to `false` when it is released.  
  
**Note:** Use [GetAxis](Input.GetAxis.md) for input that controls continuous movement.

```csharp
// Instantiates a projectile every 0.5 seconds,
// if the Fire1 button (default is Ctrl) is pressed.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public GameObject projectile;
    public float fireDelta = 0.5F;

    private float nextFire = 0.5F;
    private GameObject newProjectile;
    private float myTime = 0.0F;

    void Update()
    {
        myTime = myTime + Time.deltaTime;

        if (Input.GetButton("Fire1") && myTime > nextFire)
        {
            nextFire = myTime + fireDelta;
            newProjectile = Instantiate(projectile, transform.position, transform.rotation) as GameObject;

            // create code here that animates the newProjectile

            nextFire = nextFire - myTime;
            myTime = 0.0F;
        }
    }
}
```
