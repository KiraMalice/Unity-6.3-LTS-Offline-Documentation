---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animation.Stop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animation.Stop.html"
source_sha256: 5c0ed17b10c494a13927bec4471f9189eb2a757148b1be9d78bb3f7fda1a373f
---

# [Animation](Animation.md).Stop

[Switch to Manual](../Manual/class-Animation.md "Go to Animation Component in the Manual")

## Declaration

```csharp
public void Stop();
```

### Description

Stops all playing animations that were started with this Animation.

Stopping an animation also Rewinds it to the Start.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    Animation anim;

    void Start()
    {
        anim = GetComponent<Animation>();
    }

    void Update()
    {
        if (Input.GetButtonDown("Jump") && anim.isPlaying)
        {
            anim.Stop();
        }
    }
}
```

---

## Declaration

```csharp
public void Stop(string name);
```

### Description

Stops an animation named `name`.

Stopping an animation also Rewinds it to the Start.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    Animation anim;

    void Start()
    {
        anim = GetComponent<Animation>();
    }

    void Update()
    {
        if (Input.GetButtonDown("Jump") && anim.isPlaying)
        {
            anim.Stop("CubeJump");
        }
    }
}
```
