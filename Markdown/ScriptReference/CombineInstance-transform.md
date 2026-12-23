---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CombineInstance-transform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CombineInstance-transform.html"
source_sha256: 21a870f255fc58316a826424f6aa7961208b0fe6e4e175cf97426e43949ccf64
---

# [CombineInstance](CombineInstance.md).transform

## Declaration

```csharp
public Matrix4x4 transform;
```

### Description

A matrix used to transform vertices before combining meshes.

Use this matrix to transform vertices into a common coordinate space, such as world space, to ensure proper alignment when merging multiple meshes.
