---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject-animation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject-animation.html"
source_sha256: 81e07f61dd72ae2b4ff990c5ab9a82781240a9dabcb23ef6c6b33a65f145191f
---

**Removed**

# [GameObject](GameObject.md).animation

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
Obsolete 

public Component animation;
```

### Description

The [Animation](Animation.md) attached to this GameObject (Read Only). (Null if there is none attached).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Use GetComponent to access the animation
    void Start()
    {
        gameObject.GetComponent<Animation>().Play();
    }
}
```
