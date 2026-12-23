---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-current.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-current.html"
source_sha256: 77d1d6afbf98681aec1d354429cd3b33aa388e7e930a14c9cca66d6bde37e554
---

# [Camera](Camera.md).current

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public static Camera current;
```

### Description

The camera we are currently rendering with, for low-level render control only (Read Only).

Most of the time you will want to use [Camera.main](Camera-main.md) instead.
Use this function only when implementing one of the following events:
[MonoBehaviour.OnRenderImage](MonoBehaviour.OnRenderImage.md), [MonoBehaviour.OnPreRender](MonoBehaviour.OnPreRender.md), [MonoBehaviour.OnPostRender](MonoBehaviour.OnPostRender.md).
