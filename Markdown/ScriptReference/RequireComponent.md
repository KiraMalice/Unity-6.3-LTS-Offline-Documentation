---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RequireComponent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RequireComponent.html"
source_sha256: e34f3c08a42ed10f9578b3f29bc579b582e5d5ce99a34c551bc6c47080c116f1
---

# RequireComponent

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

The RequireComponent attribute automatically adds required components as dependencies.

When you add a script which uses RequireComponent to a GameObject, the required component is automatically added to the GameObject.
This is useful to avoid setup errors.
For example a script might require that a Rigidbody is always added to the same GameObject.
When you use RequireComponent, this is done automatically, so you are unlikely to get the setup wrong.  
  
**Note:** RequireComponent only checks for missing dependencies when [GameObject.AddComponent](GameObject.AddComponent.md) is called. This happens both in the Editor, or at runtime. Unity does not automatically add any missing dependences to the components with GameObjects that lack the new dependencies.

```csharp
using UnityEngine;

// PlayerScript requires the GameObject to have a Rigidbody component
[RequireComponent(typeof(Rigidbody))]
public class PlayerScript : MonoBehaviour
{
    Rigidbody rb;

    void Start()
    {
        rb = GetComponent<Rigidbody>();
    }

    void FixedUpdate()
    {
        rb.AddForce(Vector3.up);
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [RequireComponent](RequireComponent-ctor.md) | Require a single component. |
