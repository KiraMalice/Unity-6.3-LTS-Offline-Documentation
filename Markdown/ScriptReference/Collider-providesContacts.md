---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider-providesContacts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider-providesContacts.html"
source_sha256: bf66a23367e698f14688609d03b21fd068ae78f137e095320f8f5a9575570e8d
---

# [Collider](Collider.md).providesContacts

## Declaration

```csharp
public bool providesContacts;
```

### Description

Whether or not this Collider generates contacts for [Physics.ContactEvent](Physics.ContactEvent.md).

If this property is set to `true`, all contacts produced by this collider will appear in the buffer. If this property is set to false, contact generation will depend on these factors:

- If the Collider or its Rigidbody have a script with a [MonoBehaviour.OnCollisionStay](MonoBehaviour.OnCollisionStay.md) method, all contacts will be generated for [Physics.ContactEvent](Physics.ContactEvent.md).
- If the Collider or its Rigidbody has a script with either [MonoBehaviour.OnCollisionEnter](MonoBehaviour.OnCollisionEnter.md) or [MonoBehaviour.OnCollisionExit](MonoBehaviour.OnCollisionExit.md) but not [MonoBehaviour.OnCollisionStay](MonoBehaviour.OnCollisionStay.md), enter and exit contacts will be generated for [Physics.ContactEvent](Physics.ContactEvent.md), but not stay contacts.
- If the [PhysicsVisualizationSettings.showAllContacts](PhysicsVisualizationSettings-showAllContacts.md) property is set to true, all Colliders will generate all contacts for visualisation purposes!
