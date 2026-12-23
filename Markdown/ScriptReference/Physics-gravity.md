---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics-gravity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics-gravity.html"
source_sha256: 643007b25d9bd1192e545ec0e07179bef94ec4967c70e2ad897609eca0e30915
---

# [Physics](Physics.md).gravity

## Declaration

```csharp
public static Vector3 gravity;
```

### Description

The gravity applied to all rigid bodies in the Scene.

Gravity can be turned off for an individual rigidbody using its [Rigidbody.useGravity](Rigidbody-useGravity.md) property.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        Physics.gravity = new Vector3(0, -1.0F, 0);
    }
}
```

ParticleSystem.gravityModifiers is Obsolete.
