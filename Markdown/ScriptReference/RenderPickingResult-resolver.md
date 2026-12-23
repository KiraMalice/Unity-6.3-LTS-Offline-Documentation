---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderPickingResult-resolver.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderPickingResult-resolver.html"
source_sha256: d1981bc9e8ded5d90c9310db8f9d236c6dc9ebc376d188daa50b59aa5efb8016
---

# [RenderPickingResult](RenderPickingResult.md).resolver

## Declaration

```csharp
public HandleUtility.ResolvePickingCallback resolver;
```

### Description

The callback to invoke to resolve a picking index into a GameObject reference.

The callback is invoked only if one of the picking indices rendered ends up being the topmost one under the mouse click position.  
  
The callback is provided with a local picking index: the 0-based index that is offset from picking indices you used for rendering by subtracting [RenderPickingArgs.pickingIndex](RenderPickingArgs-pickingIndex.md).  
  
The callback returns a [GameObject](GameObject.md) reference from the given arguments. If you need more contextual data for the resolve callback to work, you can construct the callback as a lambda function from the render callback so that you can capture variables such as `pickingIndex` into it.  
  
Returns null if the picking index doesn't resolve to any GameObject. This signals Unity to end the picking loop (for finding all objects under the mouse) and to start over.  
  
Additional resources: [RenderPickingResult.resolverWithWorldPos](RenderPickingResult-resolverWithWorldPos.md).
