---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StaticBatchingUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StaticBatchingUtility.html"
source_sha256: b10aa44e5f8ef704b7fd2312ea9e4c213ec9ff19a713e893aae0d4ae41ae39a2
---

# StaticBatchingUtility

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

StaticBatchingUtility can prepare your objects to take advantage of Unity's static batching.

This step is useful as a performance optimization allowing engine to reduce number of draw-calls dramatically,
but keep amount of rendered geometry intact.  
  
By calling one of the Combine methods you will create an internal mesh which will contain combined geometry,
however each original GameObject will be present in the Scene and will be culled individually.
The fact that GameObjects can be culled individually allows run-time to render the same amount of geometry
as it would without batching, unlike combining geometry in the modeling tool. Combining geometry in the modeling tool
prevents efficient culling and results in much higher amount of geometry being rendered.  
  
Note that you do not need to call Combine methods on objects which were already marked as "Static" in the Editor. They will
be prepared for static batching automatically during the Build Player step.  
  
**IMPORTANT:** only objects with the same material can be batched, thus it is useful to share as many textures/material as you can.

### Static Methods

| Method | Description |
| --- | --- |
| [Combine](StaticBatchingUtility.Combine.md) | Combines all children GameObjects of the staticBatchRoot for static batching. |
