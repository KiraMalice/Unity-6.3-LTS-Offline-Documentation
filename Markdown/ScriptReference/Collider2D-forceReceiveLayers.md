---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D-forceReceiveLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D-forceReceiveLayers.html"
source_sha256: 10ead547b1a50b6ee0e2210ccc109142220ca60614633942e0aab98912c9747b
---

# [Collider2D](Collider2D.md).forceReceiveLayers

## Declaration

```csharp
public LayerMask forceReceiveLayers;
```

### Description

The Layers that this [Collider2D](Collider2D.md) can receive forces from during a Collision contact with another [Collider2D](Collider2D.md).

When a collision occurs between two [Collider2D](Collider2D.md), both Colliders would normally receive a force from each other that separates them. Both Colliders have a Layer assigned to them respectively, which can be the same or different Layer(s). For the forces to apply, each Collider must send a force to the Layer that is assigned to the other Collider, while also receiving a force on their own Layer from the other Collider. Thus, both Colliders must mutually agree on which Layers the forces are being sent and received.  
  
The [forceReceiveLayers](Collider2D-forceReceiveLayers.md) property allows you to select which Layers that the Collider receives force from, while [forceSendLayers](Collider2D-forceSendLayers.md) allows you to select which Layers the Collider sends a force to.  
  
**NOTES**:

- Because forces only relate to a Collision contact, this features does not apply when either [Collider2D](Collider2D.md) is set to be a trigger via [Collider2D.isTrigger](Collider2D-isTrigger.md) and does not affect mutual forces applied by a [Joint2D](Joint2D.md).
- Any [Rigidbody2D.bodyType](Rigidbody2D-bodyType.md) can send forces; however, only a [Dynamic Body Type](RigidbodyType2D.Dynamic.md) can receive forces. Neither [Kinematic Body Type](RigidbodyType2D.Kinematic.md) nor [Static Body Type](RigidbodyType2D.Static.md) can receive forces.
- Forces being sent and received do not affect Collision callbacks which are still called even if no forces are applied.
- During a Collision callback, any impulses reported by [ContactPoint2D.normalImpulse](ContactPoint2D-normalImpulse.md) or [ContactPoint2D.tangentImpulse](ContactPoint2D-tangentImpulse.md) will be the impulses that would have been applied if [forceSendLayers](Collider2D-forceSendLayers.md) and [forceReceiveLayers](Collider2D-forceReceiveLayers.md) were not used.

Additional resources: [Collider2D.forceSendLayers](Collider2D-forceSendLayers.md).
