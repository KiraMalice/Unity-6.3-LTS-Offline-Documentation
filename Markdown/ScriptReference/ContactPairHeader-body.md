---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPairHeader-body.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPairHeader-body.html"
source_sha256: aa386a44c77e1e7f716f7aed05c8ec932e2887260f2a17fcb00dcf2265c5a587
---

# [ContactPairHeader](ContactPairHeader.md).body

## Declaration

```csharp
public Component body;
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
