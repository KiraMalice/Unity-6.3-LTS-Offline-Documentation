---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow-maxSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow-maxSize.html"
source_sha256: 355a4960bfa3841229f1e92dea7725b3ef1be9eb590a77f202ced410b084213c
---

# [EditorWindow](EditorWindow.md).maxSize

## Declaration

```csharp
public Vector2 maxSize;
```

### Description

The maximum size of this window when it is floating or modal. The maximum size is not used when the window is docked.

An EditorWindow can be resized. The [maxSize](EditorWindow-maxSize.md) variable provides the largest
width and height that is supported. This is typically a Vector2(4000,4000). Note
that this size is likely to be larger than most screen resolutions.
