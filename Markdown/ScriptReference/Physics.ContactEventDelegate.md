---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.ContactEventDelegate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.ContactEventDelegate.html"
source_sha256: 8952e0555914e38b5e1310168e5e46596b0a3d02248d8ed1960bd84d10fd28e1
---

# [Physics](Physics.md).ContactEventDelegate

## Declaration

```csharp
public delegate void ContactEventDelegate(PhysicsScene scene,
ReadOnly<ContactPairHeader> headerArray);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The physics scene that the contacts belong to. |
| headerArray | A contact buffer where all the contact data of the previous simulation step is stored. |

### Description
