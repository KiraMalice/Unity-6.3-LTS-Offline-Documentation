---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Component-animation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Component-animation.html"
source_sha256: 8966935d4ea5fe09f9e8282e715a57ae4c45c93ecd6d78f361023315d1a48537
---

**Removed**

# [Component](Component.md).animation

## Declaration

```csharp
Obsolete 

public Component animation;
```

### Description

The [Animation](Animation.md) attached to this [GameObject](GameObject.md). (Null if there is none attached).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<Animation>().Play();
    }
}
```
