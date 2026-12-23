---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D-isTrigger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D-isTrigger.html"
source_sha256: 397fb3a16454f4827461a49917a6336e8ed332069a6e02302c2c3ecf3035fb45
---

# [Collider2D](Collider2D.md).isTrigger

## Declaration

```csharp
public bool isTrigger;
```

### Description

Is this collider configured as a trigger?

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Collider2D coll;

    // Use this for initialization
    void Start()
    {
        //Check if the isTrigger option on the Collider2D is set to true or false
        if (coll.isTrigger)
        {
            Debug.Log("This Collider2D can be triggered");
        }
        else if (!coll.isTrigger)
        {
            Debug.Log("This Collider2D cannot be triggered");
        }
    }
}
```
