---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchRendererGroup.SetPickingMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchRendererGroup.SetPickingMaterial.html"
source_sha256: ac6cf7eaf940b7a5bb08112c89d36e0f4fd86d93160818656e1c2dcba77d7819
---

# [BatchRendererGroup](Rendering.BatchRendererGroup.md).SetPickingMaterial

## Declaration

```csharp
public void SetPickingMaterial(Material material);
```

### Parameters

| Parameter | Description |
| --- | --- |
| material | Unity Material. |

### Description

Set the material that Unity uses to render object picking data using the draw commands in the Scene view.

**Note:** This function does not prevent Unity from unloading this material when you switch scenes. To prevent this, ensure that `Material.hideFlags` contains the flags [HideFlags.HideAndDontSave](HideFlags.HideAndDontSave.md). Additional resources: [BatchCullingViewType.Picking](Rendering.BatchCullingViewType.Picking.md), [BatchCullingOutputDrawCommands.drawCommandPickingEntityIds](Rendering.BatchCullingOutputDrawCommands-drawCommandPickingEntityIds.md)
