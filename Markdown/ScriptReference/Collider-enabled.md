---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider-enabled.html"
source_sha256: 2c68f821df254ebd3ed1d8078513763daacfb2e7056b0796c1a2c32c737d18c5
---

# [Collider](Collider.md).enabled

## Declaration

```csharp
public bool enabled;
```

### Description

Enabled Colliders will collide with other Colliders, disabled Colliders won't.

This is shown as the small checkbox in the inspector of the Colliders. It decides if a GameObject can collide with other Colliders.

```csharp
//This example enables and disables the GameObject's Collider when the space bar is pressed.
//Attach this to a GameObject and attach a Collider to the GameObject

using UnityEngine;
using UnityEngine.InputSystem;
                        
public class ColliderEnabled : MonoBehaviour
{
    Collider m_Collider;

    void Start()
    {
        //Fetch the GameObject's Collider (make sure it has a Collider component)
        m_Collider = GetComponent<Collider>();
    }

    void Update()
    {
        if (Keyboard.current.spaceKey.wasPressedThisFrame)
        {
            //Toggle the Collider on and off when pressing the space bar
            m_Collider.enabled = !m_Collider.enabled;

            //Output to console whether the Collider is on or not
            Debug.Log("Collider.enabled = " + m_Collider.enabled);
        }
    }
}
```
