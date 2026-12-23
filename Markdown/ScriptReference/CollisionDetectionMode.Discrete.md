---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CollisionDetectionMode.Discrete.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CollisionDetectionMode.Discrete.html"
source_sha256: 202b9087dc12b6ebd9f38e0f7ce06eefce327f8113a7ba134955575ea7103ee5
---

# [CollisionDetectionMode](CollisionDetectionMode.md).Discrete

## Declaration

```csharp

```

### Description

Continuous collision detection is off for this Rigidbody.

This is the default collision detection mode, and it is the fastest mode. Collisions for this collider will
only be checked at the content's [Time.fixedDeltaTime](Time-fixedDeltaTime.md).

```csharp
//This script allows you to switch collision detection mode at the press of the space key
//Attach this script to a GameObject
//Click the GameObject, go to its Inspector and click the Add Component Button. Then, go to Physics>Rigidbody.

using UnityEngine;
using UnityEngine.UI;
using UnityEngine.InputSystem;
                        
public class Example : MonoBehaviour
{
    Rigidbody m_Rigidbody;

    void Start()
    {
        m_Rigidbody = GetComponent<Rigidbody>();
    }

    public void Update()
    {
        //Press the space key to switch the collision detection mode
        if (Keyboard.current.spaceKey.wasPressedThisFrame)
            SwitchCollisionDetectionMode();
    }

    //Switch between the different Collision Detection Modes
    void SwitchCollisionDetectionMode()
    {
        switch (m_Rigidbody.collisionDetectionMode)
        {
            //If the current mode is continuous, switch it to continuous dynamic mode
            case CollisionDetectionMode.Continuous:
                m_Rigidbody.collisionDetectionMode = CollisionDetectionMode.ContinuousDynamic;
                break;
            //If the current mode is continuous dynamic, switch it to continuous speculative
            case CollisionDetectionMode.ContinuousDynamic:
                m_Rigidbody.collisionDetectionMode = CollisionDetectionMode.ContinuousSpeculative;
                break;

            // If the current mode is continuous speculative, switch it to discrete mode
            case CollisionDetectionMode.ContinuousSpeculative:
                m_Rigidbody.collisionDetectionMode = CollisionDetectionMode.Discrete;
                break;

            //If the current mode is discrete, switch it to continuous mode
            case CollisionDetectionMode.Discrete:
                m_Rigidbody.collisionDetectionMode = CollisionDetectionMode.Continuous;
                break;
        }
    }
}
```
