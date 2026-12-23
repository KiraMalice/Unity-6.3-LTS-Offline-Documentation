---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsMaterial-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsMaterial-ctor.html"
source_sha256: a0eb13b5dc28c71669460d1ef576fefa60a7322a3e594f49d41f49bae0472c96
---

# PhysicsMaterial Constructor

[Switch to Manual](../Manual/class-PhysicsMaterial.md "Go to PhysicsMaterial Component in the Manual")

## Declaration

```csharp
public PhysicsMaterial();
```

### Description

Creates a new material.

Note that although this function lets you create a new physics material from a script, it is generally easier to create and assign the material from the editor.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Collider coll;

    void Start()
    {
        coll = GetComponent<Collider>();

        PhysicsMaterial material = new PhysicsMaterial();
        material.dynamicFriction = 1;
        coll.material = material;
    }
}
```

---

## Declaration

```csharp
public PhysicsMaterial(string name);
```

### Description

Creates a new material named `name`.
