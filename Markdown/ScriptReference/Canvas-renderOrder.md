---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Canvas-renderOrder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Canvas-renderOrder.html"
source_sha256: 6300ddf64c943e794166afe31b7e2a3c8b07a7041277bc509c1fafebe0af85d9
---

# [Canvas](Canvas.md).renderOrder

## Declaration

```csharp
public int renderOrder;
```

### Description

The render order in which the canvas is being emitted to the Scene. (Read Only)

**Note:** Currently only `Screen Space - Overlay` canvases are ordered correctly as `Screen Space - Camera` and `World Space` are emitted and sorted based upon distance from the camera.
