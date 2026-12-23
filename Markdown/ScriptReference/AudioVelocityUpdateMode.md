---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioVelocityUpdateMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioVelocityUpdateMode.html"
source_sha256: b50c644a5926d7f27d2ffd66a5dcd07b9b3c6396c3535c80851b7a9310fb1035
---

# AudioVelocityUpdateMode

enumeration

## Declaration

```csharp

```

### Description

Describes when an [AudioSource](AudioSource.md) or [AudioListener](AudioListener.md) is updated.

### Properties

| Property | Description |
| --- | --- |
| [Auto](AudioVelocityUpdateMode.Auto.md) | Updates the source or listener in the MonoBehaviour.FixedUpdate loop if it is attached to a Rigidbody, dynamic MonoBehaviour.Update otherwise. |
| [Fixed](AudioVelocityUpdateMode.Fixed.md) | Updates the source or listener in the MonoBehaviour.FixedUpdate loop. |
| [Dynamic](AudioVelocityUpdateMode.Dynamic.md) | Updates the source or listener in the dynamic MonoBehaviour.Update loop. |
