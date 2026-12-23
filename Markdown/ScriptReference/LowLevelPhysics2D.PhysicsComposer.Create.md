---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsComposer.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsComposer.Create.html"
source_sha256: f8b924c5bf37a49bfccc394989054fe16087373f0b216fd77783031b1fbab980
---

# [PhysicsComposer](LowLevelPhysics2D.PhysicsComposer.md).Create

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsComposer Create(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The memory allocator to use when adding layers. It is not used to create the composer itself which must be destroyed. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**PhysicsComposer**
The new Physics Composer.

### Description

Create a Physics Composer.
NOTE: The composer implements System.IDisposable which allows you to use the "using" statement on the returned composer object to ensure it's disposed in the current scope which is only useful when using the [Allocator.Temp](Unity.Collections.Allocator.Temp.md) allocator.
However, because the composer is a struct, System.IDisposable will not be called automatically so in this case disposing or simply calling [PhysicsComposer.Destroy](LowLevelPhysics2D.PhysicsComposer.Destroy.md) must be done explicitly.
