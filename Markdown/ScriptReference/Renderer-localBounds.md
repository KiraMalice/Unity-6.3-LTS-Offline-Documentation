---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-localBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-localBounds.html"
source_sha256: bbafa40461a249f8f78c42df4514a9b1eb830d57bb79e06429d7acbf3b25c06b
---

# [Renderer](Renderer.md).localBounds

## Declaration

```csharp
public Bounds localBounds;
```

### Description

The bounding box of the renderer in local space.

This is the axis-aligned bounding box fully enclosing the object in local space.  
  
For a [SkinnedMeshRenderer](SkinnedMeshRenderer.md), default local bounds are precomputed based on animations associated with that model,
which means that the bounding box might be much bigger than the mesh itself.
When [SkinnedMeshRenderer.updateWhenOffscreen](SkinnedMeshRenderer-updateWhenOffscreen.md) is enabled, Unity recomputes the local bounds every frame.  
  
You can override the default bounding box by setting your own local space bounding box. This is mostly useful when the
renderer uses a shader that does custom vertex deformations, and the default bounding box is not accurate.
Use [ResetLocalBounds](Renderer.ResetLocalBounds.md) to remove custom bounds override. Note that the custom
local bounds value is not saved into scenes or prefabs and has to be set from a script at runtime.

```csharp
using UnityEngine;

public class DrawRendererBounds : MonoBehaviour
{
    // Draws a wireframe box around the selected object,
    // indicating local space bounding volume.
    public void OnDrawGizmosSelected()
    {
        var r = GetComponent<Renderer>();
        if (r == null)
            return;
        var bounds = r.localBounds;
        Gizmos.matrix = transform.localToWorldMatrix;
        Gizmos.color = Color.blue;
        Gizmos.DrawWireCube(bounds.center, bounds.extents * 2);
    }
}
```

Additional resources: [ResetLocalBounds](Renderer.ResetLocalBounds.md), [bounds](Renderer-bounds.md), [Bounds](Bounds.md).
