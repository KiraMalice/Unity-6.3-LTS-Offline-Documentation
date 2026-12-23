---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D-forceSendLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D-forceSendLayers.html"
source_sha256: 8acc5b97fdae79fdb20cb9699f3dd3637b08d2f8b02fdbe31c380456d8dafe41
---

# [Collider2D](Collider2D.md).forceSendLayers

## Declaration

```csharp
public LayerMask forceSendLayers;
```

### Description

The Layers that this [Collider2D](Collider2D.md) is allowed to send forces to during a Collision contact with another [Collider2D](Collider2D.md).

When a collision occurs between two [Collider2D](Collider2D.md), both Colliders would normally apply a force to each other that separates them. Both Colliders have a Layer assigned to them respectively, which can be the same or different Layer(s). For the forces to apply, each Collider must send a force to the Layer that is assigned to the other Collider, while also receiving a force on their own Layer from the other Collider. Thus, both Colliders must mutually agree on which Layers the forces are being sent and received.  
  
The [forceSendLayers](Collider2D-forceSendLayers.md) property allows you to select which Layers that the Collider sends a force to, while [forceReceiveLayers](Collider2D-forceReceiveLayers.md) allows you to select which Layers the Collider receives a force from.  
  
**NOTES**:

- Because forces only relate to a Collision contact, this features does not apply when either [Collider2D](Collider2D.md) is set to be a trigger via [Collider2D.isTrigger](Collider2D-isTrigger.md) and does not affect mutual forces applied by a [Joint2D](Joint2D.md).
- Any [Rigidbody2D.bodyType](Rigidbody2D-bodyType.md) can send forces; however, only a [Dynamic Body Type](RigidbodyType2D.Dynamic.md) can receive forces. Neither [Kinematic Body Type](RigidbodyType2D.Kinematic.md) nor [Static Body Type](RigidbodyType2D.Static.md) can receive forces.
- Forces being sent and received do not affect Collision callbacks which are still called even if no forces are applied.
- During a Collision callback, any impulses reported by [ContactPoint2D.normalImpulse](ContactPoint2D-normalImpulse.md) or [ContactPoint2D.tangentImpulse](ContactPoint2D-tangentImpulse.md) will be the impulses that would have been applied if [forceSendLayers](Collider2D-forceSendLayers.md) and [forceReceiveLayers](Collider2D-forceReceiveLayers.md) were not used.

Additional resources: [Collider2D.forceReceiveLayers](Collider2D-forceReceiveLayers.md).
