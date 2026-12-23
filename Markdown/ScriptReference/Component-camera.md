---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Component-camera.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Component-camera.html"
source_sha256: b5577839ecf1b45b57ea30988850f206a2f937b9f0216962ef455ffb6a0784b5
---

**Removed**

# [Component](Component.md).camera

## Declaration

```csharp
Obsolete 

public Component camera;
```

### Description

The [Camera](Camera.md) attached to this [GameObject](GameObject.md). (Null if there is none attached).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<Camera>().fieldOfView = 40;
    }
}
```
