---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModifiableMassProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModifiableMassProperties.html"
source_sha256: 9b0bd571fcba232aa2d28b2e8f11a58608e1817f5a920b722a2d325998600b45
---

# ModifiableMassProperties

struct in
UnityEngine

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

## Declaration

```csharp

```

### Description

Mass-related modifiable properties of a contact pair.

Mostly useful to make a collider appear lighter to the solver than it actually is when the bodies in this contact pair have very different mass values.

### Properties

| Property | Description |
| --- | --- |
| [inverseInertiaScale](ModifiableMassProperties-inverseInertiaScale.md) | The inverse inertia scaling that the solver should apply to the first body of this contact pair. |
| [inverseMassScale](ModifiableMassProperties-inverseMassScale.md) | The inverse mass scaling that the solver should apply to the first body of this contact pair. |
| [otherInverseInertiaScale](ModifiableMassProperties-otherInverseInertiaScale.md) | The inverse inertia scaling that the solver should apply to the second body of this contact pair. |
| [otherInverseMassScale](ModifiableMassProperties-otherInverseMassScale.md) | The inverse mass scaling that the solver should apply to the second body of this contact pair. |
