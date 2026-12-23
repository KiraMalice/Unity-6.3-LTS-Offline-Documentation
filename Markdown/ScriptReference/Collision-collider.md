---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision-collider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision-collider.html"
source_sha256: 568434eb83e477a6ca9e318566955b6c78e981f3cad3105a2890750bdf51bc6e
---

# [Collision](Collision.md).collider

## Declaration

```csharp
public Collider collider;
```

### Description

The [Collider](Collider.md) we hit (Read Only).

Fetch the Collider of the GameObject your GameObject hits.
To find all colliders that were hit in detail you have to iterate the contact points ([contacts](Collision-contacts.md) property).

```csharp
//In this example, the name of the GameObject that collides with your GameObject is output to the console. Then this checks the name of the Collider and if it matches with the one you specify, it outputs another message.

//Create a GameObject and make sure it has a Collider component. Attach this script to it.
//Create a second GameObject with a Collider and place it on top of the other GameObject to output that there was a collision. You can add movement to the GameObject to test more.

using UnityEngine;

public class Example : MonoBehaviour
{
    //If your GameObject starts to collide with another GameObject with a Collider
    void OnCollisionEnter(Collision collision)
    {
        //Output the Collider's GameObject's name
        Debug.Log(collision.collider.name);
    }

    //If your GameObject keeps colliding with another GameObject with a Collider, do something
    void OnCollisionStay(Collision collision)
    {
        //Check to see if the Collider's name is "Chest"
        if (collision.collider.name == "Chest")
        {
            //Output the message
            Debug.Log("Chest is here!");
        }
    }
}
```
