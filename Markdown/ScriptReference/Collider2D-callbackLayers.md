---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D-callbackLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D-callbackLayers.html"
source_sha256: 26b001d289a7c03d0819aa2e1eed227cf5acd31c80d4d28670d391a25c8bd9fe
---

# [Collider2D](Collider2D.md).callbackLayers

## Declaration

```csharp
public LayerMask callbackLayers;
```

### Description

The Layers that this [Collider2D](Collider2D.md) will report collision or trigger callbacks for during a contact with another [Collider2D](Collider2D.md).

When a contact occurs between two [Collider2D](Collider2D.md), each [Collider2D](Collider2D.md) will get a collision or trigger callback. This options allows you to select which layer(s) will produce a callback.  
  
The ability to limit which layers will result in a callback can reduce the complexity of the script inside the callback so that it can safely assume only specific layers will be reported. There is also a performance benefit in not performing callbacks that are not required.  
  
These are all the physics callbacks which are affected by callback layers:

- [OnCollisionEnter2D](Collider2D.OnCollisionEnter2D.md)
- [OnCollisionStay2D](Collider2D.OnCollisionStay2D.md)
- [OnCollisionExit2D](Collider2D.OnCollisionExit2D.md)
- [OnTriggerEnter2D](Collider2D.OnTriggerEnter2D.md)
- [OnTriggerStay2D](Collider2D.OnTriggerStay2D.md)
- [OnTriggerExit2D](Collider2D.OnTriggerExit2D.md)

**NOTES**:

- This does not control whether the [Collider2D](Collider2D.md) will come into contact or not but simply if the resultant callback will happen.
- Even if all callback layers are selected, only contacts captured via [Collider2D.contactCaptureLayers](Collider2D-contactCaptureLayers.md), will be reported.
- The other [Collider2D](Collider2D.md) involved in any contact callback disabled here will still receive callbacks defined by its own [callbackLayers](Collider2D-callbackLayers.md) property.
- Normally both the [Collider2D](Collider2D.md) and the [Rigidbody2D](Rigidbody2D.md) it is attached to receive a callback therefore this option controls both those component callbacks.
- When enabling callback layers where callbacks already exist, those contacts will not be reported as new contacts i.e. there will not be an [OnCollisionEnter2D](Collider2D.OnCollisionEnter2D.md) or [OnTriggerEnter2D](Collider2D.OnTriggerEnter2D.md) callback produced.

Additional resources: [LayerMask](LayerMask.md).
