---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DetailPrototype-positionJitter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DetailPrototype-positionJitter.html"
source_sha256: 21f0d0689ae6a0e55c40102975cd88a493efd3ee350c926533ec2df4c26cac60
---

# [DetailPrototype](DetailPrototype.md).positionJitter

## Declaration

```csharp
public float positionJitter;
```

### Description

Controls how Unity generates the detail positions.

Controls how to generate positioning, based on a value between ordered (0) and random (100). Lower values are less likely to cause overlaps but look more ordered and less random. High values look more random but have more overlaps and more gaps in between details.
