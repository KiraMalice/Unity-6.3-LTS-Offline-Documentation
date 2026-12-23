---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform-hasChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform-hasChanged.html"
source_sha256: c299a9bb3bc16f1efc44d89c5aa646cd1ff068a83ec8fbdff78d1f574a337145
---

# [Transform](Transform.md).hasChanged

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public bool hasChanged;
```

### Description

Has the transform changed since the last time the flag was set to 'false'?

A change to the transform can be anything that can cause its matrix to be recalculated: any adjustment to its position, rotation, or scale, or a change in any of its parents. Operations that can change the transform don't check if newer values differ from the previous ones before setting this flag. Setting `transform.position`, for example, always sets `hasChanged` on the transform, regardless of there being any actual change.  
  
When the object is instantiated, the position is assigned, which sets this flag to 'true'. Unity never sets it to 'false', so you have to set it to 'false' yourself if needed. You can then check this flag to determine if the object's transform has changed since the last time you set it to 'false'.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Update()
    {
        //Checking if any change happened
        if (transform.hasChanged)
        {
            print("The transform has changed!");

            //Reset the flag to start detecting change from this moment
            transform.hasChanged = false;
        }
    }
}
```
