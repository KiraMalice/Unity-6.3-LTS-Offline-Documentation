---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ConfigurableJoint-swapBodies.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ConfigurableJoint-swapBodies.html"
source_sha256: 4a6acbb359fd6faa618b2ce7b678dec6b2263d182665a875ae82a3be6b613df7
---

# [ConfigurableJoint](ConfigurableJoint.md).swapBodies

[Switch to Manual](../Manual/class-ConfigurableJoint.md "Go to ConfigurableJoint Component in the Manual")

## Declaration

```csharp
public bool swapBodies;
```

### Description

Enable this property to swap the order in which the physics engine processes the Rigidbodies involved in the joint. This results in different joint motion but has no impact on Rigidbodies and anchors.

Prior to Unity 3.4, this was wrongfully applied to all ConfigurableJoints with the `configuredInWorldSpace/`
property set. If you want to restore the behaviour of older Unity versions and you are using
`configuredInWorldSpace`, enable this property.
