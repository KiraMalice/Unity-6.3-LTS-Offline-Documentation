---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderPickingResult-resolverWithWorldPos.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderPickingResult-resolverWithWorldPos.html"
source_sha256: 4f2b0bb500995e712c2a6cf9d726df4c13dc91477100aef3e03c6886e183963d
---

# [RenderPickingResult](RenderPickingResult.md).resolverWithWorldPos

## Declaration

```csharp
public HandleUtility.ResolvePickingWithWorldPositionCallback resolverWithWorldPos;
```

### Description

The callback to invoke to resolve a picking index into a GameObject reference.

The callback is invoked only if one of the picking indices rendered ends up being the topmost one under the mouse click position.  
  
The callback is provided with a local picking index: the 0-based index that is offset from picking indices you used for rendering by subtracting [RenderPickingArgs.pickingIndex](RenderPickingArgs-pickingIndex.md), a [Vector3](Vector3.md) world position and a float depth value. This position is reconstructed from the 2D mouse position in the Scene view where the picking happened and the depth value read from the picking render texture.  
  
The callback returns a [GameObject](GameObject.md) reference from the given arguments. If you need more contextual data for the resolve callback to work, you can construct the callback as a lambda function from the render callback so that you can capture variables such as `pickingIndex` into it.  
  
Returns null if the picking index doesn't resolve to any GameObject. This signals Unity to end the picking loop (for finding all objects under the mouse) and to start over.  
  
Additional resources: [RenderPickingResult.resolver](RenderPickingResult-resolver.md).
