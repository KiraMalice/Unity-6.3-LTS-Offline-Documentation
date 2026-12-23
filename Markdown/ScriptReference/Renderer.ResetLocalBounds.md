---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer.ResetLocalBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer.ResetLocalBounds.html"
source_sha256: 4c8abb8bc125d2c6fe3c7390ec9267801d40e00073f7cb68eef17a278b60e7e5
---

# [Renderer](Renderer.md).ResetLocalBounds

## Declaration

```csharp
public void ResetLocalBounds();
```

### Description

Reset custom local space bounds.

After you have set up custom local space bounding volume override with [localBounds](Renderer-localBounds.md),
you can remove it with `ResetLocalBounds`. This makes the renderer use default local space
bounding volume.
