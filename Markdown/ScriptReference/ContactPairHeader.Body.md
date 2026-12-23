---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPairHeader.Body.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPairHeader.Body.html"
source_sha256: 2403c1b06ada1f1f8da8c081c57bffcea8c1a7188b458261c144a70cff0d45a7
---

**Method group is Obsolete**

# [ContactPairHeader](ContactPairHeader.md).Body

## Declaration

```csharp
Obsolete 

public Component Body;
```

### Description

The first [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md) in the pair.

Use with the `as` keyword to determine the actual type of the component.

```csharp
using UnityEngine;

public class Example
{
    public Rigidbody ExtractRigidbodyFromContactPairHeader(ContactPairHeader header)
    {
        return header.body as Rigidbody;
    }

    public ArticulationBody ExtractArticulationBodyFromContactPairHeader(ContactPairHeader header)
    {
        return header.body as ArticulationBody;
    }
}
```
