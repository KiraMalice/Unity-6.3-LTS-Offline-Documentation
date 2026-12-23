---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision2D-transform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision2D-transform.html"
source_sha256: 882d1e5937857224cc909aeeb298edd4fc33a81f18fdf3a7b6c04e88f51491d3
---

# [Collision2D](Collision2D.md).transform

## Declaration

```csharp
public Transform transform;
```

### Description

The Transform of the incoming object involved in the collision.

Additional resources: [Transform](Transform.md) class.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnCollisionEnter2D(Collision2D collision2D)
    {
        //If the object we collided with was an Asteroid.
        if (collision2D.transform.name == "Asteroid")
        {
            //Sets this object as the new parent of the Transform of the object involved in the collision.
            collision2D.transform.SetParent(gameObject.transform);
        }
    }
}
```
