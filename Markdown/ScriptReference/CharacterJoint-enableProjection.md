---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CharacterJoint-enableProjection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CharacterJoint-enableProjection.html"
source_sha256: afbfec73786f9e79a3030a0c6eea448b0854c0493833f74001fa2054b1fb8106
---

# [CharacterJoint](CharacterJoint.md).enableProjection

[Switch to Manual](../Manual/class-CharacterJoint.md "Go to CharacterJoint Component in the Manual")

## Declaration

```csharp
public bool enableProjection;
```

### Description

Brings violated constraints back into alignment even when the solver fails.

Projection is not a physical process and does not preserve momentum or respect collision geometry. It is best avoided if practical, but can be useful in improving simulation quality where joint separation results in unacceptable artifacts.
