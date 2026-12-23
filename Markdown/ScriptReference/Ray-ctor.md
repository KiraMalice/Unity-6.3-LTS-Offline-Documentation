---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Ray-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Ray-ctor.html"
source_sha256: f99c5a699ab54157f883f331870b29bbef96454aaec181e177ad5f5c95a84e44
---

# Ray Constructor

## Declaration

```csharp
public Ray(Vector3 origin,
Vector3 direction);
```

### Description

Creates a ray starting at `origin` along `direction`.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        // Create a ray from the transform position along the transform's z-axis
        Ray ray = new Ray(transform.position, transform.forward);
    }
}
```
